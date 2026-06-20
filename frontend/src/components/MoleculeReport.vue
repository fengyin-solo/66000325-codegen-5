<template>
  <Teleport to="body">
    <div v-if="store.showReport && store.currentReport" class="fixed inset-0 z-50 flex items-center justify-center bg-black/60 backdrop-blur-sm p-4">
      <div class="bg-slate-800 rounded-xl border border-slate-700 w-full max-w-4xl max-h-[90vh] flex flex-col shadow-2xl">
        <div class="flex items-center justify-between px-6 py-4 border-b border-slate-700">
          <div>
            <h2 class="text-xl font-bold text-cyan-400">候选分子报告</h2>
            <div class="flex gap-4 mt-1 text-xs text-slate-500">
              <span>报告编号: <span class="text-slate-400 font-mono">{{ store.currentReport.reportId }}</span></span>
              <span>生成时间: <span class="text-slate-400">{{ store.currentReport.generatedAt }}</span></span>
            </div>
          </div>
          <button @click="store.closeReport()" class="text-slate-400 hover:text-slate-200 transition p-2 rounded-lg hover:bg-slate-700">
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"/></svg>
          </button>
        </div>

        <div class="flex-1 overflow-y-auto p-6 space-y-6">
          <section>
            <h3 class="text-sm font-bold text-cyan-400 mb-3 flex items-center gap-2">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19.428 15.428a2 2 0 00-1.022-.547l-2.387-.477a6 6 0 00-3.86.517l-.318.158a6 6 0 01-3.86.517L6.05 15.21a2 2 0 00-1.806.547M8 4h8l-1 1v5.172a2 2 0 00.586 1.414l5 5c1.26 1.26.367 3.414-1.415 3.414H4.828c-1.782 0-2.674-2.154-1.414-3.414l5-5A2 2 0 009 10.172V5L8 4z"/></svg>
              结构信息
            </h3>
            <div class="bg-slate-900 rounded-lg border border-slate-700 p-4 grid grid-cols-2 md:grid-cols-3 gap-3 text-sm">
              <div class="col-span-2 md:col-span-3">
                <div class="text-xs text-slate-500">分子名称</div>
                <div class="text-lg font-bold text-slate-200">{{ store.currentReport.structure.name }}</div>
              </div>
              <div>
                <div class="text-xs text-slate-500">分类</div>
                <div class="text-cyan-400 font-medium">{{ store.currentReport.structure.category }}</div>
              </div>
              <div>
                <div class="text-xs text-slate-500">ID</div>
                <div class="text-slate-300 font-mono">#{{ store.currentReport.structure.id }}</div>
              </div>
              <div>
                <div class="text-xs text-slate-500">分子式</div>
                <div class="text-slate-300 font-mono">{{ store.currentReport.structure.formula }}</div>
              </div>
              <div>
                <div class="text-xs text-slate-500">MW (分子量)</div>
                <div class="text-slate-300 font-bold">{{ store.currentReport.structure.mw }}</div>
              </div>
              <div>
                <div class="text-xs text-slate-500">原子数</div>
                <div class="text-slate-300">{{ store.currentReport.structure.atomCount }}</div>
              </div>
              <div>
                <div class="text-xs text-slate-500">键数</div>
                <div class="text-slate-300">{{ store.currentReport.structure.bondCount }}</div>
              </div>
              <div class="col-span-2 md:col-span-3">
                <div class="text-xs text-slate-500">SMILES</div>
                <div class="text-slate-300 font-mono text-xs bg-slate-800 rounded px-2 py-1 break-all">{{ store.currentReport.structure.smiles }}</div>
              </div>
              <div class="col-span-2 md:col-span-3">
                <div class="text-xs text-slate-500 mb-1">元素标签</div>
                <div class="flex flex-wrap gap-1">
                  <span v-for="el in store.currentReport.structure.elements" :key="el" class="px-2 py-0.5 rounded text-xs font-bold" :style="{ backgroundColor: elementColors[el] || '#6b7280', color: '#fff' }">{{ el }}</span>
                </div>
              </div>
            </div>
          </section>

          <section>
            <h3 class="text-sm font-bold text-cyan-400 mb-3 flex items-center gap-2">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-3 7h3m-3 4h3m-6-4h.01M9 16h.01"/></svg>
              ADMET 性质评估
            </h3>
            <div class="grid grid-cols-2 md:grid-cols-4 gap-3 mb-3">
              <div class="bg-slate-900 rounded-lg border border-slate-700 p-3">
                <div class="text-xs text-slate-500 mb-1">LogP (脂溶性)</div>
                <div class="text-xl font-bold" :class="store.currentReport.admet.logP > 3 ? 'text-red-400' : 'text-green-400'">{{ store.currentReport.admet.logP }}</div>
                <div class="text-xs text-slate-600 mt-1">{{ store.currentReport.admet.logP > 3 ? '偏高风险' : '正常范围' }}</div>
              </div>
              <div class="bg-slate-900 rounded-lg border border-slate-700 p-3">
                <div class="text-xs text-slate-500 mb-1">LogS (溶解度)</div>
                <div class="text-xl font-bold text-cyan-400">{{ store.currentReport.admet.logS }}</div>
                <div class="text-xs text-slate-600 mt-1">溶解性能</div>
              </div>
              <div class="bg-slate-900 rounded-lg border border-slate-700 p-3">
                <div class="text-xs text-slate-500 mb-1">蛋白结合率</div>
                <div class="text-xl font-bold text-purple-400">{{ store.currentReport.admet.proteinBinding }}%</div>
                <div class="text-xs text-slate-600 mt-1">血浆蛋白</div>
              </div>
              <div class="bg-slate-900 rounded-lg border border-slate-700 p-3">
                <div class="text-xs text-slate-500 mb-1">生物利用度</div>
                <div class="text-xl font-bold" :class="store.currentReport.admet.bioavailability > 50 ? 'text-green-400' : 'text-orange-400'">{{ store.currentReport.admet.bioavailability }}%</div>
                <div class="text-xs text-slate-600 mt-1">{{ store.currentReport.admet.bioavailability > 50 ? '良好' : '需关注' }}</div>
              </div>
            </div>
            <div class="grid grid-cols-1 md:grid-cols-3 gap-3">
              <div class="rounded-lg border p-3" :class="store.currentReport.admet.toxicity.includes('高') ? 'bg-red-950/30 border-red-800' : store.currentReport.admet.toxicity.includes('中') ? 'bg-orange-950/30 border-orange-800' : 'bg-green-950/30 border-green-800'">
                <div class="text-xs text-slate-400 mb-1">毒性评估</div>
                <div class="text-lg font-bold" :class="store.currentReport.admet.toxicity.includes('高') ? 'text-red-400' : store.currentReport.admet.toxicity.includes('中') ? 'text-orange-400' : 'text-green-400'">{{ store.currentReport.admet.toxicity }}</div>
              </div>
              <div class="rounded-lg border p-3" :class="store.currentReport.admet.metabolicStability === '稳定' ? 'bg-green-950/30 border-green-800' : store.currentReport.admet.metabolicStability === '中等' ? 'bg-orange-950/30 border-orange-800' : 'bg-red-950/30 border-red-800'">
                <div class="text-xs text-slate-400 mb-1">代谢稳定性</div>
                <div class="text-lg font-bold" :class="store.currentReport.admet.metabolicStability === '稳定' ? 'text-green-400' : store.currentReport.admet.metabolicStability === '中等' ? 'text-orange-400' : 'text-red-400'">{{ store.currentReport.admet.metabolicStability }}</div>
              </div>
              <div class="rounded-lg border p-3" :class="store.currentReport.admet.ruleOfFive ? 'bg-green-950/30 border-green-800' : 'bg-red-950/30 border-red-800'">
                <div class="text-xs text-slate-400 mb-1">Lipinski 五规则</div>
                <div class="text-lg font-bold flex items-center gap-2" :class="store.currentReport.admet.ruleOfFive ? 'text-green-400' : 'text-red-400'">
                  <span>{{ store.currentReport.admet.ruleOfFive ? '✓ 通过' : '✗ 违反' }}</span>
                  <span class="text-xs text-slate-500">({{ store.currentReport.admet.violations }} 项)</span>
                </div>
              </div>
            </div>
          </section>

          <section>
            <h3 class="text-sm font-bold text-cyan-400 mb-3 flex items-center gap-2">
              <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M13.828 10.172a4 4 0 00-5.656 0l-4 4a4 4 0 105.656 5.656l1.102-1.101m-.758-4.899a4 4 0 005.656 0l4-4a4 4 0 00-5.656-5.656l-1.1 1.1"/></svg>
              相似分子推荐 (Tanimoto 相似度)
            </h3>
            <div class="bg-slate-900 rounded-lg border border-slate-700 overflow-hidden">
              <table class="w-full text-sm">
                <thead class="bg-slate-800 text-slate-400 text-xs">
                  <tr>
                    <th class="px-4 py-2 text-left font-medium">名称</th>
                    <th class="px-4 py-2 text-left font-medium">分类</th>
                    <th class="px-4 py-2 text-right font-medium">MW</th>
                    <th class="px-4 py-2 text-right font-medium">LogP</th>
                    <th class="px-4 py-2 text-right font-medium">相似度</th>
                    <th class="px-4 py-2 text-center font-medium">操作</th>
                  </tr>
                </thead>
                <tbody>
                  <tr v-for="mol in store.currentReport.similarMolecules" :key="mol.id" class="border-t border-slate-800 hover:bg-slate-800/50 transition cursor-pointer" @click="handleSelectMolecule(mol)">
                    <td class="px-4 py-2 text-slate-200 font-medium">{{ mol.name }}</td>
                    <td class="px-4 py-2 text-cyan-400 text-xs">{{ mol.category }}</td>
                    <td class="px-4 py-2 text-slate-300 text-right font-mono">{{ mol.mw }}</td>
                    <td class="px-4 py-2 text-right font-mono" :class="mol.logP > 3 ? 'text-red-400' : 'text-green-400'">{{ mol.logP }}</td>
                    <td class="px-4 py-2 text-right">
                      <span class="font-bold" :style="{ color: mol.similarity > 60 ? '#22c55e' : mol.similarity > 30 ? '#eab308' : '#94a3b8' }">{{ mol.similarity }}%</span>
                    </td>
                    <td class="px-4 py-2 text-center">
                      <button class="text-xs text-cyan-400 hover:text-cyan-300 transition">查看</button>
                    </td>
                  </tr>
                </tbody>
              </table>
            </div>
          </section>
        </div>

        <div class="flex flex-wrap gap-3 px-6 py-4 border-t border-slate-700 justify-end">
          <button @click="store.copyReportToClipboard()" class="px-4 py-2 bg-slate-700 hover:bg-slate-600 text-slate-200 rounded-lg text-sm font-medium transition flex items-center gap-2">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M8 16H6a2 2 0 01-2-2V6a2 2 0 012-2h8a2 2 0 012 2v2m-6 12h8a2 2 0 002-2v-8a2 2 0 00-2-2h-8a2 2 0 00-2 2v8a2 2 0 002 2z"/></svg>
            复制到剪贴板
          </button>
          <button @click="store.exportReportAsJSON()" class="px-4 py-2 bg-slate-700 hover:bg-slate-600 text-slate-200 rounded-lg text-sm font-medium transition flex items-center gap-2">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-4l-4 4m0 0l-4-4m4 4V4"/></svg>
            导出 JSON
          </button>
          <button @click="store.exportReportAsText()" class="px-4 py-2 bg-cyan-600 hover:bg-cyan-500 text-white rounded-lg text-sm font-medium transition flex items-center gap-2">
            <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12h6m-6 4h6m2 5H7a2 2 0 01-2-2V5a2 2 0 012-2h5.586a1 1 0 01.707.293l5.414 5.414a1 1 0 01.293.707V19a2 2 0 01-2 2z"/></svg>
            导出 TXT
          </button>
          <button @click="store.closeReport()" class="px-4 py-2 bg-slate-700 hover:bg-slate-600 text-slate-200 rounded-lg text-sm font-medium transition">
            关闭
          </button>
        </div>
      </div>
    </div>
  </Teleport>
</template>

<script setup lang="ts">
import { useMoleculeStore } from '../store/molecule'
import type { MoleculeData } from '../types'

const store = useMoleculeStore()

const elementColors: Record<string, string> = {
  C: '#6b7280', N: '#3b82f6', O: '#ef4444', S: '#eab308',
  P: '#f97316', H: '#64748b', F: '#22c55e', Cl: '#16a34a',
  Br: '#7c2d12', I: '#8b5cf6', Na: '#ec4899', K: '#a855f7'
}

function handleSelectMolecule(mol: MoleculeData) {
  store.selectMolecule(mol)
  store.closeReport()
}
</script>
