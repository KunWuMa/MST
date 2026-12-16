from revision_common import *

def main():
 d=c.load_data('development');rows=[];audit=[]
 for label in CONTEXTS:
  s=split(label);cal=s['calibration'];ev=s['evaluation'];core=s['core'];dd=c.subset(d,cal)
  assert set(cal).isdisjoint(set(ev)) and set(core).isdisjoint(set(ev)) and set(core).isdisjoint(set(cal))
  out=c.base_predictions(c.load_bundle(label),dd);simple=joblib.load(c.P/label/'simple.joblib');extra=joblib.load(c.P/label/'extra.joblib')
  for name in ['Summary_LR','Summary_XGB']:out[name]=c.cpred(simple[name]['cal'],simple[name]['model'].predict_proba(c.features(dd,name))[:,1])
  out=c.derive(out,dd,extra['pi'],extra['hard_threshold']);models=joblib.load(P/label/'summary_aug.joblib');pp=predict_aug(models,dd)
  for j,name in enumerate(NEW):out[name]=pp[:,j]
  allp=np.stack([out[m] for m in MODELS],-1);np.savez_compressed(P/label/'source_calibration_predictions.npz',predictions=allp,y=dd['y'],indices=cal,models=MODELS)
  for j,m in enumerate(MODELS):
   for burden in [.1,.2]:rows.append({'context':label,'model':m,'burden_target':burden,'threshold':float(np.quantile(allp[:,j],1-burden)),'source':'exact fitted context model on natural source calibration holdout','calibration_n':len(cal),'calibration_deaths':int(dd['y'].sum()),'evaluation_n':len(ev),'source_calibration_overlap_evaluation':0})
  rec=load(c.P/label/'training_record.json')['HardSwitch'];audit.append({'context':label,'calibration_labels_indirectly_involved_in_hard_switch_selection':True,'selection_set':'inner validation','criterion':'0.5clean validation BCE+0.5mean fixed25/50/75% sparse validation BCE after auxiliary sigmoid calibration on the source calibration holdout','tie_rule':'lower criterion; ties prefer larger threshold','selected_threshold':rec['selected'],'outer_evaluation_excluded':True,'independent_calibration_scope':'Independent of base-model fitting/selection, but auxiliary source calibration participates indirectly in hard-switch policy selection','candidates':rec['candidates']})
  print('THRESHOLDS '+label,flush=True)
 pd.DataFrame(rows).to_csv(R/'Table_strict_source_thresholds.csv',index=False,encoding='utf-8-sig');save(H/'阈值流程核查.json',{'primary_alert_policy':'Context/final exact model natural source calibration quantile; no cross-repeat OOF threshold selection','calibration_holdout_also_used_for_sigmoid_calibration':True,'explanation':'Threshold derivation and sigmoid calibration share an outer-training-only subset, which is not claimed to be independent of calibration; outer evaluation is excluded from every stage. The base predictors are fitted on the disjoint model core.','final_model_distribution':'Thresholds now use the same final fitted model that predicts test/hospital, rather than a different OOF ensemble distribution.','legacy_policy_retained_as_sensitivity':'Two-repeat source OOF mean quantile; never described as an independent internal threshold cohort.','hard_switch':audit})
 print('STRICT_THRESHOLD_DONE',flush=True)
if __name__=='__main__':main()
