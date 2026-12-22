"""Ejecuta los notebooks del repositorio en orden y exporta figuras y resultados.
Solo ejecuta código de los tres notebooks de este repositorio. Requiere NumPy, SciPy y Matplotlib.
No necesita Jupyter instalado para la comprobación por consola.
"""
from pathlib import Path
import argparse
import base64
import contextlib
import csv
import io
import json
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT=Path(__file__).resolve().parents[1]
NOTEBOOKS={
    "LO1":("U4002_LO1_Verificacion.ipynb",["fig01_crecimiento","fig02_refrigeracion"]),
    "LO2":("U4002_LO2_Verificacion.ipynb",["fig01_temperatura","fig02_correlacion","fig03_carga","fig04_potencia"]),
    "LO3":("U4002_LO3_Verificacion.ipynb",["fig01_potencia","fig02_parametros","fig03_ondas","fig04_desfase","fig05_vectores","fig06_geometria","fig07_aleta"])
}
FIELDS=["Problema","Magnitud","Analitico","Computacional","Unidad","Error_absoluto","Tolerancia","Resultado"]

def run(lo,update_notebook=False):
    name,figure_names=NOTEBOOKS[lo]
    folder=ROOT/lo
    notebook_path=folder/"notebooks"/name
    notebook=json.loads(notebook_path.read_text(encoding="utf-8"))
    namespace={"__name__":"__main__"}
    figure_index=0
    count=0
    transcript=[]
    old_show=plt.show
    plt.show=lambda *args,**kwargs: None
    previous_cwd=Path.cwd()
    os.chdir(folder/"notebooks")
    try:
        for i,cell in enumerate(notebook["cells"]):
            if cell["cell_type"]!="code": continue
            count+=1
            buffer=io.StringIO()
            plt.close("all")
            with contextlib.redirect_stdout(buffer):
                exec(compile("".join(cell["source"]),f"{lo}:cell-{i}","exec"),namespace)
            output=buffer.getvalue()
            transcript.append(output)
            outputs=[]
            if output: outputs.append({"output_type":"stream","name":"stdout","text":output.splitlines(True)})
            for fig_no in plt.get_fignums():
                if figure_index>=len(figure_names): raise RuntimeError(f"{lo}: se han generado figuras adicionales.")
                fig=plt.figure(fig_no); filename=figure_names[figure_index]+".png"
                image_buffer=io.BytesIO()
                fig.savefig(image_buffer,format="png",dpi=150,bbox_inches="tight",facecolor="white")
                content=image_buffer.getvalue()
                (folder/"figuras"/filename).write_bytes(content)
                outputs.append({"output_type":"display_data","data":{"image/png":base64.b64encode(content).decode(),"text/plain":["Figura de Matplotlib"]},"metadata":{}})
                figure_index+=1
            if update_notebook:
                cell.update(execution_count=count,outputs=outputs)
            plt.close("all")
    finally:
        plt.show=old_show
        os.chdir(previous_cwd)
    if figure_index!=len(figure_names): raise RuntimeError(f"{lo}: faltan figuras.")
    checks=namespace["checks"]
    if not checks or not all(c[-1] for c in checks): raise RuntimeError(f"{lo}: comprobación fallida o sin resultados.")
    path=folder/"resultados"/"verificacion.csv"
    # UTF-8 BOM facilita abrir en hojas de cálculo; CSV estándar con punto decimal.
    with path.open("w",encoding="utf-8-sig",newline="") as f:
        writer=csv.writer(f)
        if lo=="LO2":
            writer.writerow(["Magnitud","Analitico","Computacional","Error_absoluto","Tolerancia","Resultado"])
            for n,a,c,e,t,ok in checks: writer.writerow([n,a,c,e,t,"OK" if ok else "REVISAR"])
        else:
            writer.writerow(FIELDS)
            for p,n,a,c,u,e,t,ok in checks: writer.writerow([p,n,a,c,u,e,t,"OK" if ok else "REVISAR"])
    (folder/"resultados"/"ejecucion.txt").write_text("".join(transcript),encoding="utf-8")
    if update_notebook:
        notebook_path.write_text(json.dumps(notebook,ensure_ascii=False,indent=1),encoding="utf-8")
    print(f"{lo}: {len(checks)} comprobaciones OK, {figure_index} figuras, {count} celdas ejecutadas.")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lo",choices=["LO1","LO2","LO3","todos"],default="todos")
    parser.add_argument("--actualizar-notebook",action="store_true",help="Actualiza resultados y gráficas dentro del IPYNB.")
    args=parser.parse_args()
    for lo in NOTEBOOKS if args.lo=="todos" else [args.lo]:
        run(lo,args.actualizar_notebook)
