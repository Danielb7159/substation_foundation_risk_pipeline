import ezdxf
import pandas as pd
from pathlib import Path

def build_drawing() -> None:
    root = Path(__file__).resolve().parent.parent
    summary_path = root / "outputs" / "risk_summary.csv"
    out_dxf = root / "outputs" / "foundation_plan.dxf"

    df = pd.read_csv(summary_path)
    doc = ezdxf.new("R2010")
    msp = doc.modelspace()

    doc.layers.add("FOOTINGS", color=3)
    doc.layers.add("CENTERLINES", color=1)
    doc.layers.add("LABELS", color=7)

    spacing_x = 8.0
    for idx, row in df.iterrows():
        x0 = idx * spacing_x
        w = float(row["footing_width_m"])
        y0 = 0.0

        # Footing plan rectangle
        pts = [(x0, y0), (x0 + w, y0), (x0 + w, y0 + w), (x0, y0 + w)]
        msp.add_lwpolyline(pts, close=True, dxfattribs={"layer": "FOOTINGS"})

        # Centerlines
        cx = x0 + w / 2.0
        cy = y0 + w / 2.0
        msp.add_line((x0 - 0.5, cy), (x0 + w + 0.5, cy), dxfattribs={"layer": "CENTERLINES"})
        msp.add_line((cx, y0 - 0.5), (cx, y0 + w + 0.5), dxfattribs={"layer": "CENTERLINES"})

        # Annotation block
        label = (
            f"{row['foundation_id']} ({w:.1f}x{w:.1f}m)\\n"
            f"FoS: {row['mean_fos']:.2f} | P(<1.5): {row['prob_fos_lt_1_5']:.2%}\\n"
            f"Status: {row['status']}"
        )
        txt = msp.add_mtext(label, dxfattribs={"layer": "LABELS", "char_height": 0.28})
        txt.set_location((x0, y0 + w + 0.8))

    doc.saveas(out_dxf)
    print(f"Saved CAD drawing: {out_dxf}")

if __name__ == "__main__":
    build_drawing()
