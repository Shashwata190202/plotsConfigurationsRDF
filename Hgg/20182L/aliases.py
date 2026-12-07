import os
import copy
import inspect



# lists of samples (variables defined in samples.py are not visible here)
# H>gluglu signal samples are missing the full post-processing (no LepCut2l, LepSF2l, ...)
#signalsNoPostProc = [skey for skey in samples if 'gluglu' in skey]
#mcALL = [skey for skey in samples if skey not in ['DATA', 'Fake_lep'] + signalsNoPostProc]
mc = [skey for skey in samples if skey not in ['DATA', 'Fake_lep']]
ALL   = [skey for skey in samples]
#mc = [skey for skey in samples if skey not in ['DATA', 'Fake_lep']]
#
# List of aliases to be "defined"
# This list will NOT be the actual "Alias" of RDataFrame (as useless)
# but "Define" of all this math will be performed
#
#
# muWP  = 'cut_Tight_HWWW_tthmva_80'
# eleWP = 'mvaFall17V2Iso_WP90_SS_tthmva_70'


eleWP='mvaFall17V2Iso_WP90_tthmva_70'
muWP='cut_Tight_HWWW_tthmva_80'

# --------------------------------------------------
# QGL variables
# --------------------------------------------------

aliases['CleanJet_mass'] = {
    'expr': 'Take(Jet_mass, CleanJet_jetIdx)',
    'samples': ['DATA']
}
aliases['CleanJet_qgl'] = {
    'expr': 'Take(Jet_qgl, CleanJet_jetIdx)'
}

aliases['CleanJet_qgl_valid'] = {
    'expr': 'CleanJet_qgl[CleanJet_qgl >= 0]'
}

# Indices of valid QGL jets, sorted by increasing QGL
aliases['LowestQGLIdx'] = {
    'expr': 'Take(Nonzero(CleanJet_qgl >= 0), Argsort(CleanJet_qgl[CleanJet_qgl >= 0]))'
}

# Select events where the two lowest valid QGL values are < 0.5
aliases['QGLcut'] = {
    'expr': 'CleanJet_qgl_valid.size() >= 2 && Sort(CleanJet_qgl_valid)[0] < 0.5 && Sort(CleanJet_qgl_valid)[1] < 0.5'
}


# --------------------------------------------------
# Lowest QGL jet variables
# --------------------------------------------------

aliases['qgl_j1_lowestqgl'] = {
    'expr': 'LowestQGLIdx.size() >= 1 ? CleanJet_qgl[LowestQGLIdx[0]] : -9999.0'
}

aliases['LowestQGLJet_pt1'] = {
    'expr': 'LowestQGLIdx.size() >= 1 ? CleanJet_pt[LowestQGLIdx[0]] : -9999.0'
}

aliases['LowestQGLJet_pt2'] = {
    'expr': 'LowestQGLIdx.size() >= 2 ? CleanJet_pt[LowestQGLIdx[1]] : -9999.0'
}

aliases['LowestQGLJet_pt3'] = {
    'expr': 'LowestQGLIdx.size() >= 3 ? CleanJet_pt[LowestQGLIdx[2]] : -9999.0'
}

aliases['LowestQGLJet_eta1'] = {
    'expr': 'LowestQGLIdx.size() >= 1 ? CleanJet_eta[LowestQGLIdx[0]] : -9999.0'
}

aliases['LowestQGLJet_eta2'] = {
    'expr': 'LowestQGLIdx.size() >= 2 ? CleanJet_eta[LowestQGLIdx[1]] : -9999.0'
}

aliases['LowestQGLJet_phi1'] = {
    'expr': 'LowestQGLIdx.size() >= 1 ? CleanJet_phi[LowestQGLIdx[0]] : -9999.0'
}

aliases['LowestQGLJet_phi2'] = {
    'expr': 'LowestQGLIdx.size() >= 2 ? CleanJet_phi[LowestQGLIdx[1]] : -9999.0'
}

aliases['LowestQGLJet_mass1'] = {
    'expr': 'LowestQGLIdx.size() >= 1 ? CleanJet_mass[LowestQGLIdx[0]] : -9999.0'
}

aliases['LowestQGLJet_mass2'] = {
    'expr': 'LowestQGLIdx.size() >= 2 ? CleanJet_mass[LowestQGLIdx[1]] : -9999.0'
}


# --------------------------------------------------
# Lepton four-vectors
# --------------------------------------------------

aliases['Lepton_4DV1'] = {
    'expr': 'ROOT::Math::PtEtaPhiMVector(Lepton_pt[0], Lepton_eta[0], Lepton_phi[0], 0.0)'
}

aliases['Lepton_4DV2'] = {
    'expr': 'ROOT::Math::PtEtaPhiMVector(Lepton_pt[1], Lepton_eta[1], Lepton_phi[1], 0.0)'
}


# --------------------------------------------------
# Lowest QGL jet four-vectors
# --------------------------------------------------

aliases['LowestQGLJet_4DV1'] = {
    'expr': 'ROOT::Math::PtEtaPhiMVector(CleanJet_pt[LowestQGLIdx[0]], CleanJet_eta[LowestQGLIdx[0]], CleanJet_phi[LowestQGLIdx[0]], CleanJet_mass[LowestQGLIdx[0]])'
}

aliases['LowestQGLJet_4DV2'] = {
    'expr': 'ROOT::Math::PtEtaPhiMVector(CleanJet_pt[LowestQGLIdx[1]], CleanJet_eta[LowestQGLIdx[1]], CleanJet_phi[LowestQGLIdx[1]], CleanJet_mass[LowestQGLIdx[1]])'
}


# --------------------------------------------------
# Dijet variables
# --------------------------------------------------

aliases['mjj_qgl'] = {
    'expr': 'LowestQGLIdx.size() >= 2 ? (ROOT::Math::PtEtaPhiMVector(CleanJet_pt[LowestQGLIdx[0]], CleanJet_eta[LowestQGLIdx[0]], CleanJet_phi[LowestQGLIdx[0]], CleanJet_mass[LowestQGLIdx[0]]) + ROOT::Math::PtEtaPhiMVector(CleanJet_pt[LowestQGLIdx[1]], CleanJet_eta[LowestQGLIdx[1]], CleanJet_phi[LowestQGLIdx[1]], CleanJet_mass[LowestQGLIdx[1]])).M() : -9999.0'
}

aliases['detajj_qgl'] = {
    'expr': 'LowestQGLIdx.size() >= 2 ? abs(LowestQGLJet_eta1 - LowestQGLJet_eta2) : -9999.0'
}

# aliases['dphijj_qgl'] = {
#     'expr': 'LowestQGLIdx.size() >= 2 ? DeltaPhi(LowestQGLJet_phi1, LowestQGLJet_phi2) : -9999.0'
# }

aliases['dphijj_qgl'] = {
    'expr': 'LowestQGLIdx.size() >= 2 ? acos(cos(LowestQGLJet_phi1 - LowestQGLJet_phi2)) : -9999.0'
}

aliases['ptjj_qgl'] = {
    'expr': 'LowestQGLIdx.size() >= 2 ? (ROOT::Math::PtEtaPhiMVector(CleanJet_pt[LowestQGLIdx[0]], CleanJet_eta[LowestQGLIdx[0]], CleanJet_phi[LowestQGLIdx[0]], CleanJet_mass[LowestQGLIdx[0]]) + ROOT::Math::PtEtaPhiMVector(CleanJet_pt[LowestQGLIdx[1]], CleanJet_eta[LowestQGLIdx[1]], CleanJet_phi[LowestQGLIdx[1]], CleanJet_mass[LowestQGLIdx[1]])).Pt() : -9999.0'
}

# aliases['drjj'] = {
#     'expr': 'CleanJet_pt.size() >= 2 ? DeltaR(CleanJet_eta[0], CleanJet_eta[1], CleanJet_phi[0], CleanJet_phi[1]) : -9999.0'
# }

aliases['drjj'] = {
    'expr': 'CleanJet_pt.size() >= 2 ? sqrt(pow(CleanJet_eta[0]-CleanJet_eta[1],2) + pow(acos(cos(CleanJet_phi[0]-CleanJet_phi[1])),2)) : -9999.0'
}

# aliases['drjj_qgl'] = {
#     'expr': 'LowestQGLIdx.size() >= 2 ? DeltaR(LowestQGLJet_eta1, LowestQGLJet_eta2, LowestQGLJet_phi1, LowestQGLJet_phi2) : -9999.0'
# }

aliases['drjj_qgl'] = {
    'expr': 'LowestQGLIdx.size() >= 2 ? sqrt(pow(LowestQGLJet_eta1 - LowestQGLJet_eta2, 2) + pow(acos(cos(LowestQGLJet_phi1 - LowestQGLJet_phi2)), 2)) : -9999.0'
}


# --------------------------------------------------
# Lepton-dijet angular variables
# --------------------------------------------------

# aliases['dphilljet_qgl'] = {
#     'expr': 'LowestQGLIdx.size() >= 1 ? abs(DeltaPhi((Lepton_4DV1 + Lepton_4DV2).Phi(), LowestQGLJet_phi1)) : -9999.0'
# }

# aliases['dphilljetjet_qgl'] = {
#     'expr': 'LowestQGLIdx.size() >= 2 ? abs(DeltaPhi((Lepton_4DV1 + Lepton_4DV2).Phi(), (LowestQGLJet_4DV1 + LowestQGLJet_4DV2).Phi())) : -9999.0'
# }

aliases['dphilljet_qgl'] = {
    'expr': 'LowestQGLIdx.size() >= 1 ? acos(cos((Lepton_4DV1 + Lepton_4DV2).Phi() - LowestQGLJet_phi1)) : -9999.0'
}

aliases['dphilljetjet_qgl'] = {
    'expr': 'LowestQGLIdx.size() >= 2 ? acos(cos((Lepton_4DV1 + Lepton_4DV2).Phi() - (LowestQGLJet_4DV1 + LowestQGLJet_4DV2).Phi())) : -9999.0'
}


# --------------------------------------------------
# B-tagging variables for lowest QGL jets
# --------------------------------------------------

aliases['btagDeepBj1_lowestqgl'] = {
    'expr': 'LowestQGLIdx.size() >= 1 ? Jet_btagDeepB[CleanJet_jetIdx[LowestQGLIdx[0]]] : -9999.0'
}

aliases['btagDeepBj2_lowestqgl'] = {
    'expr': 'LowestQGLIdx.size() >= 2 ? Jet_btagDeepB[CleanJet_jetIdx[LowestQGLIdx[1]]] : -9999.0'
}

aliases['btagCSVV2j1_lowestqgl'] = {
    'expr': 'LowestQGLIdx.size() >= 1 ? Jet_btagCSVV2[CleanJet_jetIdx[LowestQGLIdx[0]]] : -9999.0'
}

aliases['btagCSVV2j2_lowestqgl'] = {
    'expr': 'LowestQGLIdx.size() >= 2 ? Jet_btagCSVV2[CleanJet_jetIdx[LowestQGLIdx[1]]] : -9999.0'
}




aliases['PromptGenLepMatch2l'] = {
    'expr': '(Lepton_promptgenmatched.size() > 0 ? Lepton_promptgenmatched[0] : 0.) * (Lepton_promptgenmatched.size() > 1 ? Lepton_promptgenmatched[0] : 0.)',
    'samples': mc
}




aliases['mumu'] = {
    'expr': '(Lepton_pdgId.size() > 0 ? Lepton_pdgId[0] : -99) * (Lepton_pdgId.size() > 1 ? Lepton_pdgId[1]: -99) == -13*13',
    'samples': ALL
}

aliases['ee'] = {
    'expr': '(Lepton_pdgId.size() > 0 ? Lepton_pdgId[0] : -99) * (Lepton_pdgId.size() > 1 ? Lepton_pdgId[1]: -99) == -11*11',
    'samples': ALL
}




# -------- lepton WP
aliases['LepWPCut'] = {
    'expr': 'LepCut2l__ele_'+eleWP+'__mu_'+muWP ,
    'samples': ALL
}



# ---------------------------- btagging (new)
#
# bWP_medium_deepB = '0.4168'
#

aliases['bVeto'] = {
    'expr' : 'ROOT::VecOps::Sum(Take(Jet_btagDeepB,CleanJet_jetIdx)[CleanJet_pt > 20 && abs(CleanJet_eta) < 2.5] > 0.4168) == 0',
    'samples': ALL
}

aliases['bReq'] = {
    'expr' : 'ROOT::VecOps::Sum(Take(Jet_btagDeepB,CleanJet_jetIdx)[CleanJet_pt > 20 && abs(CleanJet_eta) < 2.5] > 0.4168) >= 1',
    'samples': ALL
}

aliases['bVetoSF'] = {
    'expr' : 'ROOT::VecOps::Product(Take(Jet_btagSF_deepcsv_shape,CleanJet_jetIdx)[CleanJet_pt > 20 && abs(CleanJet_eta) < 2.5])',
    'samples': mc
}

aliases['bReqSF'] = {
    'expr' : 'ROOT::VecOps::Product(Take(Jet_btagSF_deepcsv_shape,CleanJet_jetIdx)[CleanJet_pt > 30 && abs(CleanJet_eta) < 2.5])',
    'samples': mc
}

aliases['btagSF'] = {
    'expr': 'bVeto*bVetoSF + bReq*bReqSF',
    'samples': mc
}





# --------------------------- PU weights
aliases['Jet_PUIDSF'] = {
  'expr' : 'ROOT::VecOps::Product(Jet_PUIDSF_loose[Jet_jetId>=2])',
  'samples': mc
}

aliases['Jet_PUIDSF_up'] = {
  'expr' : 'ROOT::VecOps::Product(Jet_PUIDSF_loose_up[Jet_jetId>=2])',
  'samples': mc
}

aliases['Jet_PUIDSF_down'] = {
  'expr' : 'ROOT::VecOps::Product(Jet_PUIDSF_loose_down[Jet_jetId>=2])',
  'samples': mc
}



aliases['LepWPSF'] = {
    'expr': 'LepSF2l__ele_'+eleWP+'__mu_'+muWP,
    'samples': mc
}


# see:
# https://github.com/latinos/LatinoAnalysis/blob/master/NanoGardener/python/data/formulasToAdd_MC_2018.py
#


# variations
aliases['SFweightEleUp'] = {
    'expr': 'LepSF2l__ele_'+eleWP+'__Up',
    'samples': mc
}
aliases['SFweightEleDown'] = {
    'expr': 'LepSF2l__ele_'+eleWP+'__Do',
    'samples': mc
}
aliases['SFweightMuUp'] = {
    'expr': 'LepSF2l__mu_'+muWP+'__Up',
    'samples': mc
}
aliases['SFweightMuDown'] = {
    'expr': 'LepSF2l__mu_'+muWP+'__Do',
    'samples': mc
}




aliases['Top_pTrw'] = {
  'expr': '(topGenPt * antitopGenPt > 0.) * (TMath::Sqrt(TMath::Exp(0.0615 - 0.0005 * topGenPt) * TMath::Exp(0.0615 - 0.0005 * antitopGenPt))) + (topGenPt * antitopGenPt <= 0.)',
  'samples': ['top']
}






#
# external defined variable: c++ code
#

aliases['myVariableMll'] = {
  'external' : "code/mymll.c",
  'variables': ["Lepton_pt[0]", "Lepton_eta[0]", "Lepton_phi[0]", "Lepton_pt[1]", "Lepton_eta[1]", "Lepton_phi[1]"],
  'function' : 'calculate_mass',
  'samples': mc
}



#
# if some variables are not defined but they are needed as inputs of the TMVA, define them!
#

aliases['ptj1'] = {
    'expr': 'CleanJet_pt.size() > 0 ? CleanJet_pt[0] : -9999.',
    'samples' : ALL
}

aliases['njet'] = {
    'expr': 'Sum(CleanJet_pt>30)',
    'samples' : ALL
}

#
# example of TMVA usage (BDT weights in code/), not used in the analysis
#
# aliases['myVariableBDT'] = {
#   'variables': ["pt1", "ptj1", "mll", "njet"],
#   'function' : 'TMVA',
#   'xmlfile'  : 'code/TMVAClassification_BDTG.weights.xml',
#   'samples': ALL
# }






















