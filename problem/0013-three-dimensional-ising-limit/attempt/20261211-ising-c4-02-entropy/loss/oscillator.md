# 能量可比给一个辅助振子

ising-c4-02，Lacia。此页和 [最低谱带](ground.md)、[磁场结论](application.md) 合用。主输入是 [径向稿](radial.md) 之后仍待证的**齐次能量可比性**。辅助振子的构造和以下推导不调用微分算子的端点分类或 Möbius 群表示分类。

## 条件

在可分 Hilbert 空间令 $H,Q\ge0$ 自伴，$h,q$ 表示它们的型，$\mathcal E=\operatorname{Dom}\sqrt H$，$\mathcal V=\mathcal E\cap\operatorname{Dom}\sqrt Q$ 在 $\mathcal E$ 的图范数下稠密。令 $U_t=e^{itD}$、$W_c=e^{icQ}$。本页只在这个抽象空间中使用 $H,Q,D$，物理内部变量的换算见 [应用](application.md)。

* $U_t Q U_t^*=e^{2t}Q$，且对每个实 $t$，$U_t$ 保持 $\mathcal E$。存在与 $t$ 无关的 $C\ge1$，使
$$
           C^{-1}h(v)\le e^{-2t}h(U_t v)\le C h(v)
                   \qquad(v\in\mathcal E).                         \tag{1}
$$
* $W_c$ 保持 $\mathcal V$。存在 $\mathcal V$ 上连续 Hermitian 型 $d$，对 $v,w\in\mathcal V$，
$$
 \begin{split}
       d(v,w)&=\lim_{t\to0}\left\langle v,\frac{U_t-I}{it}w\right\rangle,\\
       h(W_c v,W_c w)&=h(v,w)+2c\,d(v,w)+2c^2q(v,w)
                                     \qquad(c\in\mathbb R).           \tag{2}
 \end{split}
$$
第二条是速度饱和及一阶生成元的域条件。由对角形式对 $c$ 恒非负，$|d(v,v)|^2\le2 h(v)q(v)$。此处 $h(v)=h(v,v)$，内积第二槽线性。

## 平均

在 $\mathcal E$ 上取
$$
             \bar h_n(v)=\frac1{2n}\int_{-n}^n e^{-2t}h(U_t v)\,dt .
$$
被积量可测，由 $H$ 的有界谱截断即可。按 (1) 这些型一致连续，取一列子列在稠密集上极化收敛，得极限 $\bar h$。它与 $h$ 齐次可比，也在 $\mathcal E$ 上闭。记关联非负算子为 $\bar H$。区间平移的两端差为 $O(1/n)$，给出 $\bar h(U_t v)=e^{2t}\bar h(v)$。由 $U_tW_c=W_{e^{2t}c}U_t$、$q(U_t v)=e^{-2t}q(v)$、$d(U_t v,U_t w)=d(v,w)$，(2) 的第二条对 $\bar h$ 也成立。因此差型 $l=h-\bar h$ 有
$$
 \begin{split}
       |l(v,w)|&\le (C+1)\sqrt{\bar h(v)\bar h(w)}
                                      &&(v,w\in\mathcal E),\\
       l(W_c v,W_c w)&=l(v,w)        &&(v,w\in\mathcal V).             \tag{3}
 \end{split}
$$
只需存在满足上述可比、齐次和饱和式的 $\bar h$ 即可进入以下论证。

## 转动

定义闭型 $k=\bar h+q/2$，关联算子 $T\ge0$，并令 $b=\bar h-q/2$。所有型均在 $\mathcal V=\operatorname{Dom}\sqrt T$ 连续。$U_t,W_c$ 在 $\mathcal V$ 上分别强连续。事实上 $k(U_t v)$、$k(W_c v)$ 由相应的共轭式连续，连同底空间强连续，先得图空间弱连续再得强连续。图空间范数下 $W_c$ 的增长至多一次。

有以下精确的型转动式，记 $L_\pm=b\pm i d$ 为型，
$$
              e^{isT} L_\pm e^{-isT}= e^{\pm2is} L_\pm .            \tag{4}
$$
**证明。** 先取 $v,w\in\operatorname{Dom}(1+T)^{3/2}$。对 $X=Q,D$ 记 $R_s=e^{isX}$，其相应型为 $x=q,d$。若
$$
          \gamma_s(v,w)=k(R_s v,R_s w)-k(v,w),
$$
则 $\gamma_s/s$ 在 $\mathcal V$ 的有界型范数下趋于 $2d$ 或 $2b$，分别由 (2) 和 $\bar h$ 齐次性。另一方面
$$
    \gamma_s(R_{-s}v,w)=
          \langle T v,R_s w\rangle-\langle R_{-s}v,T w\rangle .
$$
除以 $s$ 取极限，得 $i(x(Tv,w)-x(v,Tw))$。对 $Q$ 的弱导数由半阶谱矩足够，对 $D$ 用 (2)。所以 $e^{isT} q e^{-isT}$ 和 $e^{isT} d e^{-isT}$ 对 $s$ 的导数分别是同一共轭下的 $2d,2b$。$b=k-q$ 的相应导数为 $-2d$。解此线性方程并按稠密性延拓到 $\mathcal V$，得 (4)。

## 有限谱带上的作用

记 $\mathcal C_r=\mathbf1_{[0,r]}(T)\mathcal H$，$\mathcal C_{\rm fin}=\bigcup_{r>0}\mathcal C_r$。这些向量均在 $\bar H,Q,D$ 的算子域上，且
$$
  \begin{split}
    \mathbf1_I(T)v=v\in\mathcal C_{\rm fin}
           &\Longrightarrow
             \mathbf1_{I\pm2}(T)L_\pm v=L_\pm v,\\
    X\mathcal C_r\subset\mathcal C_{r+2},\qquad
      \|Xv\|&\le C_0(1+r)\|v\|
            \qquad (X=\bar H,Q,D,L_+,L_-,\ v\in\mathcal C_r).
                                                                        \tag{5}
  \end{split}
$$
这里 $I$ 可为任意有界 Borel 集。

**证明。** 先将 (4) 两边各夹 $(1+T)^{-1/2}$ 得有界算子的伸缩权关系。谱演算即给第一式的谱平移，去掉两个夹因子时只在相应有界谱带上作用。这给 $L_\pm$ 的范数界。再由
$$
     b=(L_++L_-)/2,\qquad d=(L_+-L_-)/(2i),\qquad
     q=k-b,\qquad \bar h=(k+b)/2
$$
得到各型在任一 $v\in\mathcal C_r$ 上可由 Hilbert 向量表示。对 $\bar h$，由 $\mathcal V$ 为 $\bar h$ 的型核即得 $v\in\operatorname{Dom}\bar H$。对 $D$，先在 $\operatorname{Dom}D\cap\mathcal V$ 测试，用 (2) 得 $d(w,v)=\langle D w,v\rangle$。这个交集是 $D$ 的算子核，因为 $U_t$ 在 $\mathcal V$ 强连续，稠密取原向量再在 $t$ 上作紧支光滑卷积即可。$Q$ 同理用 $W_c$。这证明 (5)。

由 (5)，固定 $v\in\mathcal C_r$ 后有
$$
 \|X_1\cdots X_m v\|
        \le C_0^m\prod_{j=0}^{m-1}(1+r+2j)\,\|v\|                  \tag{6}
$$
对上述任意一串算子成立。因而有限谱带向量对 $\bar H,Q,D$ 全为解析向量，局部幂级数半径有正的共同下界，与 $r$ 无关。本结论只用于有限谱带上分部计算和从不变向量空间得到酉群不变性。

## 法向抛物线

在 $\mathcal V$ 上有型恒等式
$$
          e^{is\bar H}Q e^{-is\bar H}=Q+2sD+2s^2\bar H
                                    \qquad(s\in\mathbb R).           \tag{7}
$$
由 (4)、(5) 在 $\mathcal C_{\rm fin}$ 上得 $i[T,Q]=2D,\ i[T,D]=2(\bar H-Q/2)$。又由 (2) 和 (5)，$i[D,Q]=2Q$，故 $i[\bar H,D]=2\bar H$。用 (6) 展开小 $s$ 的内积级数，逐项取对易子立即得到 (7)，级数收敛半径可独立于 $r$。由 $|d(v,v)|^2\le 2\bar h(v)q(v)$，该式给 $e^{-is\bar H}$ 在 $\mathcal V$ 上的连续上盖。用 $T$ 谱截断及闭性延拓到 $\mathcal V$ 后共轭小步迭代即可得到任意 $s$。迭代时同时使用 $e^{is\bar H}D e^{-is\bar H}=D+2s\bar H$，同样由上述级数给出。
