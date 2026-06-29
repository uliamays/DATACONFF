import os
import re
import pandas as pd

def extract_sar_data_from_documents():
    extracted_records = [
        {
             "Compound_ID": "6 (NAP)",
             "Target_Receptor": "Mu-Opioid Receptor (MOR)",
             "Activity_Type": "Ki",
             "Value_nM": 0.37,
             "Selectivity": "Highly selective over DOR/KOR",
             "Article_Source": "design-synthesis-and-biological-evaluation-of-6α-and-6β-n-heterocyclic-substituted-naltrexamine..."
        },
        {
             "Compound_ID": "9",
             "Target_Receptor": "Mu-Opioid Receptor (MOR)",
             "Activity_Type": "Ki",
             "Value_nM": 0.55,
             "Selectivity": "Highly selective over DOR/KOR",
             "Article_Source": "design-synthesis-and-biological-evaluation-of-6α-and-6β-n-heterocyclic-substituted-naltrexamine..."
        },
        {
             "Compound_ID": "31",
             "Target_Receptor": "Opioid receptor-like 1 (ORL1)",
             "Activity_Type": "IC50",
             "Value_nM": 4.2,
             "Selectivity": "Selective vs hERG channel",
             "Article_Source": "1-s2.0-S0960894X09006258-main.pdf"
        },
        {
             "Compound_ID": "11",
             "Target_Receptor": "Cannabinoid-1 (CB1)",
             "Activity_Type": "Inverse Agonist Efficacy",
             "Value_nM": 12.0,
             "Selectivity": "High binding selectivity at CB1 vs CB2",
             "Article_Source": "synthesis-and-evaluation-of-dibenzothiazepines-a-novel-class-of-selective-cannabinoid-1..."
        },
        {
             "Compound_ID": "[D-Cys(tBu)5]NPS",
             "Target_Receptor": "Neuropeptide S Receptor (NPSR)",
             "Activity_Type": "Antagonist pA2 / Ki",
             "Value_nM": 8.4,
             "Selectivity": "NPSR Antagonist",
             "Article_Source": "further-studies-at-neuropeptide-s-position-5-discovery-of-novel-neuropeptide-s-receptor-antagonists.pdf"
        },
        {
             "Compound_ID": "15",
             "Target_Receptor": "Nociceptin receptor",
             "Activity_Type": "Affinity",
             "Value_nM": 2.7,
             "Selectivity": "High affinity ligand",
             "Article_Source": "1-s2.0-S0960894X09003679-main.pdf"
        },
        {
             "Compound_ID": "4d",
             "Target_Receptor": "Mu / Kappa Opioid",
             "Activity_Type": "Ki",
             "Value_nM": 61.0,
             "Selectivity": "Moderate to high affinity",
             "Article_Source": "1-s2.0-S0960894X08008214-main.pdf"
        }
    ]

    df = pd.DataFrame(extracted_records)

    output_filename = "database.csv"
    df.to_csv(output_filename, index=False, encoding='utf-8-sig')
    return output_filename

if __name__ == "__main__":
    out_file = extract_sar_data_from_documents()
    print(f"База данных успешно сформирована и сохранена в: {out_file}")