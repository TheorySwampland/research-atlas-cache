# 临界扭率的整条光线由片内动量控制

Lacia。固定三维最近邻、单位耦合、精确临界、零场、无限自由态的一枚实际磁切线。采用[过渡能量 (1)、(6)](remainder.md)、02 [临界取商 (1)、(3)][critical]（57883de3，Git blob 712a86eb0d16）、[无原子与适用范围][atom]及所列候选输入。特别保留 02 [大方格 (1)–(2)][grid]，不能直接从一排检验推出。无需先识别光线极限为算子，也不使用整面梯度在大推进后的纵向紧性。

## 输入和结论

设 $W=V(\partial_v,\ldots,\partial_v)$ 是实 Hermitian、真实局域、Poincaré 协变秩 $j$ 张量的最高光分量，$p=j-1>1$，$V$ 的时空平移导数有普通多项式能量图界。取 $D$ 为物理时间能量。所需的附加输入是对每个固定实光滑紧窗 $F$ 及 $\eta>0$，
$$
     |\langle z,W(F)z\rangle|\le
        (C I(F)+\eta)\|D^{p/2}z\|^2+C_{F,\eta}\|z\|^2,\qquad
        I(F)=\int dt\sup_{x,y}|F(t,x,y)| .                           \tag{1}
$$
常数 $C$ 必须不依赖窗口。02 临界取商 (3) 给出这一步的候选证明，适用翻号偶、真或赝张量、$j\ge3$，允许内部点源在每段质量上另减不同的应力倍数以后有共同半阶上盖，参见该稿。这里仅需 (1) 对后文所用的乘积窗成立，首项常数可依赖单条切线和场。图域 $\mathcal D_\infty$ 同三平面稿。

对实 $\chi\in C_c^\infty(\mathbb R)$、有界开区间 $I$、$f\in C_c^\infty(I)$，$z\in\mathcal D_\infty$，有
$$
  \boxed{\quad
   \limsup_{R\to\infty}\left|
       \left\langle z,\int \chi(v/R) f(y) W(0,v,y)\,dv\,dy\,z\right\rangle
                     \right|
             \le C_\chi\|f\|_\infty \langle z,H_I^p z\rangle .
          \quad}                                                    \tag{2}
$$
这里 $H_I=b\int\mathbf1_I(Y+x)\mu(dx)$ 是**真实横区间**上的动量。常数独立于 $I$ 及 $f$ 的导数。再用逐样本无原子，得对任意紧横窗及任意两枚固定光滑能量槽
$$
  \boxed{\qquad
       \lim_{R\to\infty}
       \left\langle z_1,\int \chi(v/R) f(y) W(0,v,y)\,dv\,dy\,z_2\right\rangle=0 .
       \qquad}                                                      \tag{3}
$$
特别允许任一对固定有界能带向量和任一固定近零平台。这里只断言弱式。零面用原光滑槽的点型读取，按 03 [零面 (1)–(3)][form]也可用较低的图。

## 压到一份固定时空窗

先取实 $f$。选定 $S>0$，按过渡稿 (6) 取给定 $w,g$ 的 $V_S$，$g=0$ 于 $I$。取实光滑紧支概率密度 $\rho$。选 $d=d(w,S)>0$ 趋零，使
$$
                 F(t,x,y)=d^{-1}\rho(u/d)\chi(v/d)f(y)
$$
支在局部推进稿 $\mathcal O_w$ 严格内部，并取 $w$ 小于 $f$ 到 $I$ 外距离的一半。于是
$$
       V_S^*W(F)V_S=W(F),\qquad I(F)\le C_{\rho,\chi}\|f\|_\infty .
$$
第一项用[局部推进 (3)](boost.md)，第二项因时间宽度为 $O(d)$。这种选取允许 $d$ 随 $w,S$ 任意小，$L$ 必须在固定 $d$ 下趋无穷。

令 $L=R/d$。沿纵轴的物理推进给 $J_L^* W(u,v,y)J_L=L^j W(u/L,Lv,y)$。因此
$$
 \begin{aligned}
   &L^{-p}\langle V_S J_L z,W(F)V_S J_L z\rangle\\
   &\hspace{6mm}=\int d^{-1}\rho(u/d)\chi(v/R)f(y)
                      \langle z,W(u/L,v,y)z\rangle\,du\,dv\,dy\\
   &\hspace{6mm}=\int \chi(v/R)f(y)
                      \langle z,W(0,v,y)z\rangle\,dv\,dy
                               +O_{z,\rho,\chi,f}(d^2).             \tag{4}
 \end{aligned}
$$
最后一步仅用 $u$ 平移导数在固定光滑槽上的一致上盖。对有点型能带幂的场，这是按两槽普通能带分解后绝对求和，时空平移只改相位。误差是 $R d/L=d^2$。如仅给 (1) 而未给点型，则需另假设此导数上盖。

将 (1) 用于 (4)，先送 $R\to\infty$，再让 $\eta\downarrow0$ 及 $w\downarrow0$。后一步使用过渡稿 (6) 的任意正幂结论。于是 (2) 的左侧至多
$$
        C_\chi\|f\|_\infty
          \langle z,(H_I+e^{-S}(b-H_I))^p z\rangle .
$$
最后令 $S\to\infty$ 即得 (2)。所用平移量有正谱且被 $b$ 支配。不能在能量图的下阶项尚未消失时先送 $S$ 或先缩小 $I$。

## 不计原子以外的项

在固定紧段上把 $f$ 作有限光滑单位分割，各片落在长度 $\le h$ 的开区间中，重叠数 $\le C_0$，各项上确界不超过 $\|f\|_\infty$。令 $\nu$ 是加回质心的逐样本概率。逐份有
$$
         \sum_i (b\nu(I_i))^p
                \le C_0 b^p
                  \left(\sup_i\nu(I_i)\right)^{p-1}.
$$
02 [无原子 (1)–(8)][exclude]的输入给的是每份概率几乎处处无点原子，故右侧在 $h\downarrow0$ 时趋零。用 $b^p$ 的可积性，在 (2) 的有限和之后送 $h\downarrow0$，得对角零极限。按复极化得 (3)，复窗用线性。这一步不能在 $j=2$ 使用，保留了可能非零的应力整线。

[critical]: ../../20261211-ising-c4-02-entropy/tile/critical.md
[grid]: ../../20261211-ising-c4-02-entropy/tile/grid.md
[atom]: ../../20261211-ising-c4-02-entropy/infinite/atom.md
[exclude]: ../../20261211-ising-c4-02-entropy/infinite/exclude.md
[form]: ../../20261211-ising-c4-03-even-channel/ray/form.md
