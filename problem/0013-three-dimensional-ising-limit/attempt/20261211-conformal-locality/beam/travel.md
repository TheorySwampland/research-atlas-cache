# 整份横向位置分布的传播距离

Lacia。固定题定三维最近邻临界零场自由态的一条实际切线。用 02 [分位数 (1)、(4)][rank]、[内部型 (1)–(3)][internal]与[截锥条带 (2)][heat]及其候选上游。03 [两面 (1)–(2)][face]用同一底距离比较两个时刻的取样律。本页只用**单次**余弦传播和两端各自的投影，不用同时取样，也不需无原子。

## 传播

非真空内部空间上 $H=M^2$，记 $p$ 为内部位置概率，均值零，$Q=\Lambda^2=\int x^2dp(x)$。以 $q_p\in L^2_0(0,1)$ 记分位函数，令 $D_Rp$ 表 $x\mapsto Rx$ 的推前。$W_2(p,p')=\|q_p-q_{p'}\|_2$，$E_A$ 为 $p\in A$ 的乘法投影。对任意两个 Borel 集 $A,B$，以
$$
       d_R=\inf_{p\in A,\ q\in B}W_2(q,D_Rp)
$$
记距离。则
$$
 \boxed{\begin{aligned}
     E_B\cos(tM)E_A&=0 &&(|t|<d_1),\\
     \|E_B e^{-sH} E_A\|&\le e^{-d_1^2/(4s)} &&(s>0).
 \end{aligned}}                                                     \tag{1}
$$
第二式含精确前因子一。以下 $R>1,\ h=(R-1)/(4R)$，定义实频酉
$$
        S_R(z)=e^{-izQ}e^{-ihH/z}e^{iRzQ},\qquad z\in\mathbb R^\times .
$$
按相位 $e^{izt}$ 对应延迟 $t$。该酉的上半面收缩解析延拓满足
$$
 \boxed{\begin{aligned}
       \|E_B S_R(z) E_A\|
          &\le \exp\!\left(-\frac{\Im z}{R-1}d_R^2\right)
                                      &&(\Im z>0),\\
       \operatorname{supp}\mathcal F^{-1}_{z\to t}
                   (E_B S_R(z)E_A)
          &\subset [d_R^2/(R-1),\infty).
 \end{aligned}}                                                     \tag{2}
$$
特别取 $z=in$ 给临界权热传递 $e^{nQ}e^{-hH/n}e^{-RnQ}$。估计区分长度相等但分位函数不同的两端。$S_R$ 是 02 [保楔稿 (1)][wedge]在 $b$ 纤维剥去外横自由传播后的内部因子。

式 (2) 是 03 [二次代价 (1)、(3)][cost]、[整份分布的最小延迟 (1)–(3)][delay]的换元，取该稿 $s=1/R,\ t=1$，对应 $B_{1,1/R}(z)$。下面仅补转到实余弦的步骤，供和[分位相位](rank.md)合用。

## 热界转余弦

03 延迟稿 (3) 对任意两枚分位紧集已有 (1) 第二式。一般的 Borel 窗可对指定测试先从内部取紧逼近，因为二阶矩有限、居中的概率空间在 $W_2$ 下等距于可分 Hilbert 空间的闭锥，向量谱测度内正则。

令 $l=d_1>0$。
这里简述转余弦支撑的常数。以两端单位测试配成 $F_0(z)=\langle w,e^{-zH}v\rangle$，$\Re z>0$ 时模至多一。于 $\Re\zeta>0$，$F_0(1/(4\zeta))e^{l^2\zeta}$ 在正实轴及虚轴的模至多一。分两象限用最大值原理，增长仅一次指数，原点用小圆并令其半径趋零，得内部亦然。由 Gaussian 公式，
$$
     \sqrt{\pi/\zeta}\,F_0(1/(4\zeta))
        =\int_0^\infty e^{-r\zeta}
              \langle w,\cos(\sqrt r M)v\rangle\,\frac{dr}{\sqrt r}.
$$
故右边被积密度在 $r<l^2$ 为零。具体与支在 $(-\infty,l^2)$ 的光滑紧窗配对，把反演竖线向右推，窗的指数上端严格较小，分部支付竖向尾。强连续性给 $|t|<l$ 上余弦配对恒零。

因此若在 $H$ 的谱上作偶余弦窗 $f(M)$，$\operatorname{supp}\widehat f\subset[-L,L]$，则 $E_B f(M) E_A=0$ 于 $d_1>L$。这对真实形状作比较，即使 $\Lambda$ 的两个谱段完全重合也适用。

[rank]: ../../20261211-ising-c4-02-entropy/review/rank.md
[internal]: ../../20261211-ising-c4-02-entropy/review/internal.md
[heat]: ../../20261211-ising-c4-02-entropy/heat.md
[wedge]: ../../20261211-ising-c4-02-entropy/loss/radial.md
[face]: ../../20261211-ising-c4-03-even-channel/segment/face.md

[cost]: ../../20261211-ising-c4-03-even-channel/balance/cost.md
[delay]: ../../20261211-ising-c4-03-even-channel/cone/delay.md
