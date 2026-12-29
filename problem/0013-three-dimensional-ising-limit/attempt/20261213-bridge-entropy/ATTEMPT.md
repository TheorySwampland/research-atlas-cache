# 三维 Ising 的临界磁响应与尺度唯一性

* **目标**　固定三维立方格、最近邻单位耦合、精确临界、零外场、无限体积自由态，解决 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)，兼顾 [Atlas #13](../../problem.md) 的 Ising CFT 目标。
* **路线**　从一张只留一个自由站的真面读出有号剪切响应，再用同一份迹谱连接原格斜角、横面传递和短端作用。
* **状态**　**C 未解。** 2026-12-13 开始。接续[单磁源动力学](../20261213-single-source-dynamics/ATTEMPT.md)，本目录独立维护。下文均为纸面候选，沿用所引结果的前提和量词，未做 Lean 核验。
* **一句话结论**　若 C 失败，几乎每张这样的面上，仅用同一个剪切响应的三阶导数作二幂缩放和非负线性组合，就能在复紧集上一致逼近右半平面内任意在正实轴取实值的全纯函数。

## 本轮主结果

[本轮索引与未决问题](work/lresult.md)　[一个自由站与访问频率](work/lvisit.md)　[全纯函数的正系数合成](work/lhol.md)　[斜角变号范围](work/lturn.md)　[横面谱恒等式](work/lspectrum.md)　[曲率和式](work/lsum.md)

另见[真实球面通量](work/lsflux.md)、[两应力的短端展开](work/lrwall.md)、[奇异壁与应力](work/lrslot.md)、[最近邻改键的全部共振](work/lpenvelope.md)及[两迹相位荷](work/lcharge.md)。

## 此前的斜向键差与球面损失

[上轮索引与未决问题](work/kresult.md)　[斜向键差与分段势](work/kaxis.md)　[弱号的全轴等式](work/kequal.md)　[相对输运界](work/ktransport.md)　[单中心损失](work/ksdisk.md)　[大球的曲率项](work/ktangent.md)

另见[单层剪切复零点](work/kzero.md)、[解析作用与真实条件内核](work/krgibbs.md)、[三球下降式](work/krward.md)、[一张普通圆柱片识别体场](work/kkstrip.md)及[简单周期的实反号](work/kpstep.md)。

## 此前的加速面与曲率压差

[上轮索引与未决问题](work/jresult.md)　[加速面与三维双锥](work/jlocal.md)　[两种加速度恢复物理平移](work/jkshift.md)　[非脐曲面](work/jsurface.md)　[修正压差的下降式](work/jgradient.md)　[原格长弦公式](work/jsnoise.md)

另见[逐边微分](work/jledge.md)和[周期分支的复零点](work/jjzero.md)。

## 此前的三壳方向与球面曲率

[上轮索引与未决问题](work/iresult.md)　[逐尺度方向](work/idirection.md)　[单倍率两壳判据](work/istep.md)　[三壳等号](work/iconvex.md)　[局部平移排除](work/islocal.md)　[混合曲率](work/icross.md)

另见[直扭线形状导数](work/ilshape.md)、[平面单源识别](work/ikbit.md)、[三球压差](work/irbudget.md)与[补温压力解析性](work/ijpressure.md)。

## 此前的扭线和真热荷

[上轮索引与未决问题](work/hresult.md)　[原格传递](work/hlattice.md)　[粗糙管稳定](work/htube.md)　[偶谱重数](work/hrank.md)　[实线源](work/hsource.md)　[真热荷总和式](work/hrcharge.md)

## 此前的扭线和体热法向

[上轮索引与未决问题](work/gresult.md)　[有号实场差](work/gsigned.md)　[原格线扰动稳定性](work/gweak.md)　[扭线最低维数](work/gforce.md)　[补温后双尺度比较](work/grstability.md)

## 此前的扭线和正壁前沿

见[上轮索引](work/fresult.md)、[扭线角比较](work/ftorder.md)和[根磁幅](work/ftdrift.md)。

## 此前的正壁磁响应与磁连通函数

见[上轮索引](work/eresult.md)。

## 此前的正壁位移与原格四点

见[上轮索引](work/dresult.md)。

## 此前的真面与 Yang–Lee 边缘

见[上轮索引](work/irresult.md)。

## 此前的球面作用与尺度方向

见[上轮索引](work/wallresult.md)、[平行面片](work/walldirection.md)、[奇异作用](work/wallsew.md)和[热轴单值性](work/wallaxis.md)。

## 此前的临界温度轴与尺度方向

见[上轮索引](work/scatterresult.md)。

## 此前的原格条件互信息与正反热波

见[上轮索引](work/noiseresult.md)。

## 此前的单站尾与二次变形

见[上轮索引与判断](work/rootresult.md)。

## 此前的磁场方向与热交换

见[磁场方向、真实伸缩与全阶热交换](work/flowtest.md)。

## 此前的偏置守恒与有效作用

[过零磁层、偏置守恒与有效作用的梯度展开](work/bias.md)为本轮证明索引及未决问题。

* **唯一性。** [单截面导数 (2)、(6)](work/coneupperwave.md)把整段增量改进到逐截面估计，尚缺反向上界。在简单周期假设下，[补温相位微分 (1)–(2)](work/periodictrace.md)精确给出一枚固定局部格扰动产生应力迹的系数，尚不能证明该系数消失。
* **解析 EFT。** [任意光滑磁化的二阶梯度项](work/analyticgradient.md)允许变号。[非零平台全阶展开](work/analytictower.md)及[大幅延拓](work/analyticpatch.md)给出 Gevrey 轮廓指数小的截断误差。指定磁源横截过零时，首个压力损失改由[零集面积分](work/rampsurface.md)控制。
* **跨尺度观测。** [偏置守恒 (1)–(5)](work/biasbalance.md)证明远端亏损必有有限距离的严格补偿。同一压力泛函的[长波极限](work/biaslimit.md)读取梯度自由能，[远端响应](work/biasrecover.md)则恢复全部零场磁律。

## 此前的全局作用与磁投影

[全局有效作用、磁投影的整密度与径向导数](work/action.md)是本轮证明索引，列出全部新增推导与未决问题。

* **解析 EFT。** [全局增长律 (2)](work/actioncost.md)控制每枚实际切线上任意实磁化的有效作用。[大磁化首项 (1)](work/actionlimit.md)确定精确局域系数，未假设伸缩不变。
* **磁场分布。** [虚轴衰减 (1)](work/fouriercost.md)用同一有号源的实压力控制特征函数。[给定外部后的密度](work/conditionaldensity.md)在内部限制线性无关时几乎必然处处实正且有整延拓。[统一下界](work/uniformdensity.md)还允许无条件的正交单位探针和切线一起变化。
* **唯一性。** [一次径向导数 (2)](work/pwavesign.md)在充分大的固定偶阶、几乎每个单一非例外构型上只缺单侧估计，尚无显式阶数门槛。另一条路由[截锥增量 (1)](work/rgplus.md)将所需的统一上界放宽至沿一个无穷序列的 $O(T^{-1/4})$。两处估计都未取得。[稀疏改键](work/cyclebond.md)只在简单周期假设下适用。

## 此前的临界动量 EFT

[临界 EFT 证明索引与未决问题](work/criticaleft.md)列出本轮推导和各自的适用范围。

* **C 的单个读数。** [固定分量 (1)–(3)](work/onecomponent.md) 在题定临界零场的无限格上只用同一构型的四点一、二阶动量导数和一个二点谱值。若 C 失败，有共同的二幂子列使该读数几乎处处趋于非零。若 C 成立，在每个非例外紧片上一致趋零。[逐点维数消元](work/onejet.md) 用单磁软奇性排除伪解，无需拟合磁维数。
* **临界 EFT。** [全空间勒让德反演](work/criticalfredholm.md)及[一致解析性](work/criticalprofile.md)适用于有限方差的有号磁源。[原格谱下界](work/latticecone.md)给出[全阶非例外动量解析性](work/criticalmomentum.md)。[单通道分解](work/criticalchannel.md)和[真实反演](work/criticalvertex.md)区分磁首项的抵消与热交换的保留。[三维逐级谱](work/bulkspectrum.md)把四点顶角的红外热响应与伸缩后场的高频特征值联系起来。
* **控制流动方向。** 软热通道有严格的径向符号，尚不能控制硬动量的反对称导数组合。另有[磁轴补偿](work/fieldward.md)。如果存在移动遍历概率且低标量只有热与单重率三方向，则[临界面真解析](work/analyticphase.md)，[任意弱正铁磁装饰](work/phaseforge.md)经调温能连续改变相位。此为条件分支，未排除周期。
* **面缺陷。** [增强面的选相](work/planesign.md)覆盖每一正增强量。[硬壁极限](work/orderedwall.md)给出两侧体场共用一个符号的条件独立极限。

## 此前的严格升温 EFT

[研究入口与未决问题](work/eft.md)列出严格升温的四条证明线。

* **EFT 解析性。** [全局勒让德对偶 (1)](work/eftonto.md) 及[无动量截断的顶角 (1)](work/eftvertex.md) 给出真实磁化的可逆性和逐腿方差归一后的统一阶乘界。另有[磁热联合复盘](work/hotcomplex.md)与[真实应力尺度上的剪切](work/hotstress.md)。热侧结论统一于严格正的热参数紧段。
* **解析边界。** [轴向管域 (1)–(2)](work/eftchannel.md) 给出所有奇数子集的精确质量阈值。故一张单频磁源在 $2n$ 阶的波数半径分别为奇 $n$ 时的 $m/n$ 和偶 $n$ 时的 $m/(n-1)$。[全阶相加](work/eftwave.md)通常只剩 Gevrey 一阶的梯度展开。这里的奇点结论针对连通核。
* **唯一性。** [消热后的三点积分 (10)](work/hotstress.md) 只剩一个方向的估计。另一项[单样本检测 (1)](work/eftsignal.md)可只读正低频源没有直接激发的高频带。尚未证明所需上界。
* **对非固定动力学的限制。** [一维中心 (1)](work/onecenter.md) 在移动遍历分支只有热与单重边缘低标量时，把整个切线集锁为单一周期圈，连[固定小加键后的互离裸点](work/periodpoint.md)也按幂精度锁相。这是有条件的分支定理，尚未排除周期，也未覆盖所有稀疏游走。

## 较早的结果与未决问题

从截锥增量、铁磁矩阵序到早期临界结果，按原先次序保存在[此前研究索引](work/ghistory.md)。
