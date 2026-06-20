<template>
  <div class="min-h-screen bg-slate-900 text-slate-200">
    <header class="border-b border-slate-700 px-6 py-4 flex items-center justify-between">
      <div>
        <h1 class="text-2xl font-bold text-cyan-400">药物分子 3D 结构与 ADMET 性质预测</h1>
        <p class="text-sm text-slate-500 mt-1">SMILES解析 · Three.js球棍模型 · ADMET预测 · Tanimoto相似搜索</p>
      </div>
      <button @click="store.generateReport()" class="px-4 py-2 bg-cyan-600 hover:bg-cyan-500 text-white rounded-lg text-sm font-medium transition flex items-center gap-2 shadow-lg shadow-cyan-900/30">
        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/></svg>
        生成报告
      </button>
    </header>
    <div class="flex flex-col lg:flex-row gap-4 p-4">
      <div class="lg:w-1/4 space-y-4">
        <MoleculeSearch />
      </div>
      <div class="lg:w-1/2 space-y-4">
        <MoleculeViewer />
      </div>
      <div class="lg:w-1/4 space-y-4">
        <AdmetPanel />
      </div>
    </div>
    <MoleculeReport />
  </div>
</template>

<script setup lang="ts">
import { onMounted } from 'vue'
import { useMoleculeStore } from './store/molecule'
import MoleculeViewer from './components/MoleculeViewer.vue'
import AdmetPanel from './components/AdmetPanel.vue'
import MoleculeSearch from './components/MoleculeSearch.vue'
import MoleculeReport from './components/MoleculeReport.vue'

const store = useMoleculeStore()
onMounted(() => store.loadMolecules())
</script>
