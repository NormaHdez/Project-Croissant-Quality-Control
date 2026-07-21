import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

# Web App Title (English)
st.title("Croissant Quality Control Dashboard")
st.write("Automated Statistical Process Control (SPC) and multi-batch sampling system for laminated dough.")

# --- CUSTOM VISUAL INSPECTION GALLERY ---
st.subheader("Visual Inspection Gallery")

col1, col2 = st.columns(2)

with col1:
    try:
        st.image("ideal_croissant.jpg", caption="Figure 1. Ideal raw croissant sample", use_container_width=True)
    except:
        st.info("Upload 'ideal_croissant.jpg'")

with col2:
    try:
        st.image("rejected_croissant.jpg", caption="Figure 2. Examples of rejected pieces", use_container_width=True)
    except:
        st.info("Upload 'rejected_croissant.jpg'")

try:
    st.image("r_a_croissant.jpg", caption="Figure 3. Comparison between rejected and approved pieces from the same batch", use_container_width=True)
except:
    st.info("Upload 'r_a_croissant.jpg'")

st.markdown("---")

# File Uploader Widget
uploaded_file = st.file_uploader("Upload your production CSV file (croissant_production.csv)", type=["csv"])

if uploaded_file is not None:
    # Read uploaded file
    df = pd.read_csv(uploaded_file)
    
    # Clean whitespace in status column
    df['status'] = df['status'].str.strip()

    st.subheader("Production Data Overview")
    # Mostrar la vista previa con el índice iniciando en 1
    df_preview = df.head().copy()
    df_preview.index = range(1, len(df_preview) + 1)
    st.dataframe(df_preview)

    # --- INSPECTION PARAMETERS (MIL-STD-105E) ---
    st.sidebar.header("MIL-STD-105E Parameters")
    aql_level = st.sidebar.selectbox("Acceptable Quality Level (AQL)", [1.0, 2.5, 4.0])
    
    acceptance_number = 1  # Ac
    rejection_number = 2   # Re

    st.sidebar.markdown("---")
    st.sidebar.write(f"**Batch Criterion:** Ac <= {acceptance_number} | Re >= {rejection_number}")

    # --- MULTI-BATCH ANALYSIS ---
    st.subheader("Batch Inspection Verdict & Parameter Averages")
    
    batch_groups = df.groupby('batch_id')
    batch_results = []

    for batch_id, group in batch_groups:
        total_in_batch = len(group)
        defects_in_batch = len(group[group['status'] == 'rejected'])
        
        # Calcular promedios de los parámetros clave para este lote
        avg_weight = group['piece_weight_g'].mean()
        avg_length = group['piece_long_cm'].mean()
        
        if defects_in_batch <= acceptance_number:
            decision = "BATCH APPROVED"
        elif defects_in_batch >= rejection_number:
            decision = "BATCH REJECTED"
        else:
            decision = "TECHNICAL REVIEW"
            
        batch_results.append({
            'Batch ID': batch_id,
            'Total Pieces': total_in_batch,
            'Defects Found': defects_in_batch,
            'Avg Weight (g)': round(avg_weight, 2),
            'Avg Length (cm)': round(avg_length, 2),
            'Inspection Status': decision
        })

    results_df = pd.DataFrame(batch_results)
    # Hacer que la tabla principal comience a contar desde 1 en lugar de 0
    results_df.index = range(1, len(results_df) + 1)
    st.dataframe(results_df, use_container_width=True)

    # --- 📝 EXECUTIVE SUMMARY & CONCLUSION ---
    st.markdown("---")
    st.subheader("Executive Conclusion & Report")
    
    total_batches = len(results_df)
    approved_batches = len(results_df[results_df['Inspection Status'].str.contains('APPROVED')])
    rejected_batches = len(results_df[results_df['Inspection Status'].str.contains('REJECTED')])
    global_defects = len(df[df['status'] == 'rejected'])
    global_rate = (global_defects / len(df)) * 100

    # Construir desglose detallado por lote para el reporte ejecutivo
    batch_breakdown = ""
    for idx, row in results_df.iterrows():
        batch_breakdown += f"    - **Batch {row['Batch ID']}:** {row['Defects Found']} defective piece(s) out of {row['Total Pieces']} | Avg Weight: {row['Avg Weight (g)']}g | Avg Length: {row['Avg Length (cm)']}cm | Status: {row['Inspection Status']}\n"

    conclusion_text = f"""
    - **Total Batches Evaluated:** {total_batches}
    - **Approved Batches:** {approved_batches}
    - **Rejected Batches:** {rejected_batches}
    - **Global Rejection Rate:** {global_rate:.2f}%
    
    **Detailed Breakdown per Batch:**
{batch_breakdown}
    """
    
    st.markdown(conclusion_text)

    if rejected_batches > 0:
        st.warning("⚠️ **Operational Alert:** Process variability detected. Review lamination parameters, dough resting times, and individual cutting weights in the marked batches.")
    else:
        st.success("🎉 **Process Under Control:** All evaluated batches comply with the established quality standards.")

    # --- DOWNLOAD REPORT BUTTON ---
    csv_report = results_df.to_csv(index=True).encode('utf-8')
    st.download_button(
        label="Download Inspection Report (CSV)",
        data=csv_report,
        file_name='quality_inspection_report.csv',
        mime='text/csv',
    )

    # --- GENERAL DEFECT MAP (WEIGHT VS LENGTH) ---
    st.subheader("General Defect Map (Weight vs Length)")
    fig, ax = plt.subplots(figsize=(10, 5))
    
    approved_pieces = df[df['status'] == 'approved']
    rejected_pieces = df[df['status'] == 'rejected']

    ax.scatter(approved_pieces['piece_weight_g'], approved_pieces['piece_long_cm'], color='green', alpha=0.6, label='Approved')
    ax.scatter(rejected_pieces['piece_weight_g'], rejected_pieces['piece_long_cm'], color='red', alpha=0.9, label='Rejected', marker='x')
    
    ax.set_xlabel("Weight (g)")
    ax.set_ylabel("Length (cm)")
    ax.legend()
    ax.grid(True, linestyle='--', alpha=0.5)
    
    st.pyplot(fig)

else:
    st.info("Please upload a CSV file in the menu to start the batch evaluation.")