import os
import pandas as pd
import shutil

# Predefined headers mapping (all as sets and uppercase)
HEADER_MAP = {
    "Eric_lte_1": {
        "CELL","DAY","ENDC_DRB_EST_SR_NUM_ERIL (#)","ENDC_DRB_EST_SR_DEN_ERIL (#)",
        "ACB_RRC_EST_SR_DEN_NIOT_ERIL (#)","RRC_EST_SR_NUM_NIOT_ERIL (#)",
        "S1MME_EST_SR_DEN_NIOT_ERIL (#)","S1MME_EST_SR_NUM_NIOT_ERIL (#)",
        "PMPDCPVOLDLDRBQCI2 (#)","PMPDCPVOLDLDRBQCI3 (#)","PMPDCPVOLDLDRBQCI4 (#)",
        "PMPDCPVOLDLDRBQCI6 (#)","PMPDCPVOLDLDRBQCI7 (#)","PMPDCPVOLDLDRBQCI8 (#)",
    },
    "Eric_lte_2": {
        "CELL","DAY","PMERABRELABNORMALMMEQCI192 (#)","PMHOEXESUCC (#)",
        "PMHOEXESUCCSRVCC (#)","PMRASUCCCBRA (#)","PMRAMSG2ATTCBRA (#)","PMRAATTCBRA (#)",
        "PMRAFAILCBRAMSG2DISC (#)","PMRAFAILCBRAMSG1DISCSCHED (#)","PMRAFAILCBRAMSG1DISCOOC (#)",
        "PMCELLDOWNTIMEAUTO_ERIL (#)","PMCELLDOWNTIMEMAN_ERIL (#)","PMRRCCONNLEVSUM (#)",
    },
    "Eric_lte_3": {
        "CELL","DAY","PMRRCCONNESTABATTREATTCE2_I (#)","PMRRCCONNESTABATTMTA (#)",
        "PMERABRELABNORMALENBQCI2 (#)","PMERABRELABNORMALENBQCI3 (#)",
        "PMERABRELABNORMALENBQCI4 (#)","PMERABRELABNORMALENBQCI6 (#)",
        "PMERABRELABNORMALENBQCI7 (#)","PMERABRELABNORMALENBQCI8 (#)",
        "PMERABRELABNORMALENBQCI9 (#)","PMERABRELABNORMALENBQCI161 (#)",
    },
    "Eric_nr_1": {
        "CELL","DAY","PMENDCSETUPSCGUESUCC_NR (#)","PMENDCSETUPUESUCC_NR (#)",
        "PMENDCSETUPSCGUEATT_NR (#)","PMENDCSETUPUEATT_NR (#)",
        "NR_SA_DRB_EST_SR_NUM_ERIN (#)","NR_SA_DRB_EST_SR_DEN_ERIN (#)",
        "NR_SA_RRC_EST_SR_DEN_ERIN (#)","NR_SA_RRC_EST_SR_NUM_ERIN (#)",
        "NR_SA_NGSIG_EST_SR_DEN_ERIN (#)","NR_SA_NGSIG_EST_SR_NUM_ERIN (#)",
        "PMENDCRELUENORMAL_NR (#)","PMENDCRELUEABNORMALMENB_NR (#)",
    },
    "Nokia_lte_1": {
        "CELL","DAY","IP_TPUT_VOL_DL_QCI_6 (#)","IP_TPUT_VOL_DL_QCI_7 (#)",
        "IP_TPUT_VOL_DL_QCI_8 (#)","IP_TPUT_VOL_DL_QCI_9 (#)","IP_TPUT_TIME_UL_QCI_6 (#)",
        "IP_TPUT_TIME_UL_QCI_7 (#)","IP_TPUT_TIME_UL_QCI_8 (#)","IP_TPUT_TIME_UL_QCI_9 (#)",
        "ERAB_REL_ENB_RNL_INA (#)","ERAB_REL_ENB_RNL_RED (#)","EPC_EPS_BEARER_REL_REQ_NORM (#)",
    },
    "Nokia_lte_2": {
        "CELL","DAY","SIGN_CONN_ESTAB_COMP (#)","SIGN_CONN_ESTAB_ATT_MO_S (#)",
        "SIGN_CONN_ESTAB_ATT_MT (#)","SIGN_CONN_ESTAB_ATT_MO_D (#)",
        "SIGN_CONN_ESTAB_ATT_DEL_TOL (#)","SIGN_CONN_ESTAB_ATT_HIPRIO (#)",
        "SIGN_CONN_ESTAB_ATT_EMG (#)","IP_TPUT_VOL_UL_QCI_6 (#)","IP_TPUT_VOL_UL_QCI_7 (#)",
    },
    "Nokia_nr_1": {
        "CELL","DAY","X2_SGNB_RECONF_ACK_RECEIVED (#)","X2_SGNB_ADD_REQ_ACK_SENT (#)",
        "X2_SGNB_RECONF_RECEIVED (#)","X2_SGNB_RECONF_T (#)","SGNB_RELEASE_REQ_UE_INACT (#)",
    },
 "Nokia_nr_2": {
        "CELL","DAY",
        "PUSCH_CP_INI_VOL_64TBL_MCS28 (#)","PRACH_SLOTS_PUSCH_TIME (#)",
        "X2_SGNB_RECONF_ACK_SN_CH_RCVD (#)","X2_SGNB_CHG_CONF_RECEIVED (#)",
        "X2_SGNB_ADD_REQ_SN_CH_RCVD (#)","X2_SGNB_CHG_REQD_SENT (#)",
        "RA_MSG3_RECEP (#)","RA_COMP_DED_PRMBL (#)","RA_ATT_CONT_A_PRMBL_SSB_SUM (#)"
     },
    "SA_Eric_nr_1": {
        "CELL","DAY","NR_SA_DRB_EST_SR_NUM_ERIN (#)","NR_SA_DRB_EST_SR_DEN_ERIN (#)",
        "NR_SA_RRC_EST_SR_DEN_ERIN (#)","NR_SA_RRC_EST_SR_NUM_ERIN (#)",
        "NR_SA_NGSIG_EST_SR_DEN_ERIN (#)","NR_SA_NGSIG_EST_SR_NUM_ERIN (#)",
        "PMDRBRELNORMAL5QI2_NR (#)","PMDRBRELNORMAL5QI3_NR (#)","PMDRBRELNORMAL5QI4_NR (#)",
    },
    "SA_Nokia_nr_1": {
        "CELL","DAY",
        "NR_SA_DRB_EST_SR_NUM_NOKN (#)","NR_SA_DRB_EST_SR_DEN_NOKN (#)",
        "NR_SA_RRC_EST_SR_DEN_NOKN (#)","NR_SA_RRC_EST_SR_NUM_NOKN (#)",
        "NR_SA_NGSIG_EST_SR_DEN_NOKN (#)","NR_SA_NGSIG_EST_SR_NUM_NOKN (#)",
        "NG_FLOW_REL_PMQ2 (#)","NG_FLOW_REL_PMQ3 (#)","NG_FLOW_REL_PMQ4 (#)",
        "NG_FLOW_REL_PMQ6 (#)","NG_FLOW_REL_PMQ7 (#)","NG_FLOW_REL_PMQ8 (#)","NG_FLOW_REL_PMQ9 (#)",
        "NG_FLOW_REL_GNB_NG_RESET_PMQ2 (#)","NG_FLOW_REL_GNB_NG_RESET_PMQ3 (#)","NG_FLOW_REL_GNB_NG_RESET_PMQ4 (#)",
        "NG_FLOW_REL_GNB_NG_RESET_PMQ6 (#)","NG_FLOW_REL_GNB_NG_RESET_PMQ7 (#)","NG_FLOW_REL_GNB_NG_RESET_PMQ8 (#)","NG_FLOW_REL_GNB_NG_RESET_PMQ9 (#)",
        "NG_FLOW_REL_GNB_RLF_PMQ2 (#)","NG_FLOW_REL_GNB_RLF_PMQ3 (#)","NG_FLOW_REL_GNB_RLF_PMQ4 (#)"
    },
   "SA_Nokia_nr_2": {
        "CELL","DAY",
       "PDSCH_INI_VOL_64TBL_MCS27 (#)","PDSCH_INI_VOL_64TBL_MCS28 (#)",
        "PDSCH_INI_VOL_256TBL_MCS00 (#)","PDSCH_INI_VOL_256TBL_MCS27 (#)"
    },
    "SA_Nokia_nr_3": {
        "CELL","DAY","PUSCH_CP_INI_VOL_256TBL_MCS10 (#)","PUSCH_CP_INI_VOL_256TBL_MCS11 (#)"
    }
}


# Track how many times a name was used
name_counter = {}

def match_header(header_cols):
    header_set = set(col.strip().upper() for col in header_cols)
    for name, expected_set in HEADER_MAP.items():
        if expected_set.issubset(header_set):
            return name
    return None

def process_files(input_path, output_path):
    os.makedirs(output_path, exist_ok=True)

    total_input = 0
    total_output = 0

    for file in os.listdir(input_path):
        filepath = os.path.join(input_path, file)

        if file.endswith(".csv") or file.endswith(".xlsx"):
            total_input += 1
        else:
            print(f"⚠ Skipped non-supported file: {file}")
            continue

        if file.endswith(".csv"):
            df = pd.read_csv(filepath, nrows=0)
        elif file.endswith(".xlsx"):
            df = pd.read_excel(filepath, nrows=0)

        matched_name = match_header(df.columns)

        if matched_name:
            count = name_counter.get(matched_name, 0)
            new_name = f"{matched_name}.csv" if count == 0 else f"{matched_name}_{count}.csv"
            name_counter[matched_name] = count + 1

            output_file = os.path.join(output_path, new_name)

            # Always save as CSV
            if file.endswith(".csv"):
                shutil.copy(filepath, output_file)
            else:
                pd.read_excel(filepath).to_csv(output_file, index=False)

            print(f"✅ Copied {file} → {new_name}")
            total_output += 1
        else:
            print(f"⚠ No match found for {file}, skipped.")

    # Final summary line
    print(f"\n📊 Summary: Total input files = {total_input}, Total output files = {total_output}")

if __name__ == "__main__":
    input_path = r"C:\Cops_rename\input"
    output_path = r"C:\Cops_rename\output"
    process_files(input_path, output_path)