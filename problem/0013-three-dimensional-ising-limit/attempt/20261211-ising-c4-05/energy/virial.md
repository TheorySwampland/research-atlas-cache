# 实预解窗的长度平方余项

**ising-05 第三批，Lacia，2026-12-12 UTC，条件证明。** 用[实预解窗](resolvent.md)、[无接触公式](transfer.md)、02 的[逐条长度识别](../../20261211-ising-c4-02-entropy/review/orbit.md)、[内部双对易子 (1)–(3)](../../20261211-ising-c4-02-entropy/review/internal.md)和 t13t [单磁质量支撑 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)及其候选前提。本页 (1)–(2) 与 02 [单磁范数稿 (1)–(2)](../../20261211-ising-c4-02-entropy/front/variance.md) 同一内容分别核算，单位对应见[允许缺口](allowance.md)。在单条实际磁切线上，设 $M$ 为内部质量，$X=\Lambda^2$ 为内部位置的二阶矩。本页的 $X$ 只指算子。$J$ 为单磁等距嵌入，$\rho$ 为真实磁质量测度，$N$ 为其自变量。$P=JJ^*$，$M Jf=J[N f]$，$P$ 约化 $M$。

## 量与结论

$q>0$ 为预解参数，点号表 $q\partial_q$。记
$$
 \begin{gathered}
     G=M^2+q,\qquad d_q=N^2+q,\qquad f_q=d_q^{-1},\qquad w=J f_q,\\
     F_j=\int d_q^{-j}\,d\rho,\qquad A=F_3,\qquad
     k=\|\sqrt Xw\|^2,\qquad D=4(F_3-q F_4)-k,\\
     d=3+\dot A/A,\qquad e=D/A,\qquad
     \nu=d-\tfrac12 e=\tfrac13 d+\frac{k}{2A} .
 \end{gathered}
$$
$D$ 正是[实预解角矩判据 (5)](resolvent.md)的预解差。

有 $Xw\in\operatorname{Dom}M$，且
$$
     \boxed{\quad
              \|\sqrt G Xw\|^2=4k .
           \quad}                                                  \tag{1}
$$
对任意实常数 $\delta$ 设
$$
    L_\delta=\left\|\sqrt G\left[\frac{Xw}{4}
                     -G^{-1}(\delta-2M^2/G)w\right]\right\|^2 ,
                         \qquad L_*=\inf_{\delta\in\mathbb R}L_\delta .
$$
则
$$
 \boxed{\begin{aligned}
     L_\delta&=(q\partial_q+3-\delta)^2 A
            -\tfrac12(q\partial_q+5/2-\delta)D ,\\
     \frac{L_\delta}A&=(\delta-d+e/4)^2+
                             \dot\nu+\frac e4-\frac{e^2}{16},\\
     \dot\nu&=L_*/A-e/4+e^2/16 .
 \end{aligned}}                                                     \tag{2}
$$
这里无需磁质量有密度，也不把同一条切线当作伸缩不变。关联的回归结论见[允许正缺口的单窗判据](allowance.md)。

## 零端磁源与质量图范数

用内部质量型 $\mathfrak m(u,v)=\langle Mu,Mv\rangle$。由[内部双对易子 (3)](../../20261211-ising-c4-02-entropy/review/internal.md)，对实光滑紧支函数 $l$ 与 $v\in\operatorname{Dom} M\cap\operatorname{Dom}\sqrt X$ 有
$$
  \mathfrak m(l(X)v,l(X)v)
       -\Re\mathfrak m(v,l(X)^2 v)=4\langle v,X l'(X)^2v\rangle .
                                                                    \tag{3}
$$
说明从指数公式的过渡。写 $U_t=e^{itX}$，由 $U_{-t}M^2U_t=M^2+4tD_0+4t^2 X$ 的型等式，得
$[U_s,[M^2,U_t]]=-8st\,X U_{s+t}$，先作用于两份共同型域向量。可把四项同时提到同一个指数，使用共轭二次多项式的二重差，故不需给 $D_0$ 指定算子域。共同域因 $U_t$ 保持，质量图增长至多线性，$X^{1/2}$ 图不变，故对 $s,t$ 分别用 $l$ 的 Fourier 系数积分得到 (3)。该稿中的 $D_0$ 为径向生成型，这里与预解差无关。

取偶 Schwartz 函数 $H$，余弦原像支在 $[0,1]$，$H(0)=1$。令
$$
         c_h=J[H(hN)],\qquad w_h=G^{-1}c_h,\qquad h\downarrow0 .
$$
$w_h$ 在上面共同域且 $G w_h=c_h$，由偶 Schwartz 窗的长度图连续性。磁长度支撑给 $\mathbf1_{X\le h^2} c_h=c_h$，且 $\|c_h\|\le C h^{-\delta_+}$，$0<\delta_+<1/4$，用质量增长上盖。$w_h\to w$ 于 $\operatorname{Dom}\sqrt G$，因 $F_1<\infty$。又 $w\in\operatorname{Dom}X$，可用[磁谱稿 (3) 后](../../20261211-conformal-locality/light/wave.md)的 $X J[e^{-tN^2}]$ 上盖后按 $e^{-qt}$ 积分。该上盖在 $\Lambda^2$ 的全内部图中也成立，证明为同稿所用的余弦分片后逐片对 $X$ 用支撑半径平方。

若 $l(0)=0$，将 (3) 左侧质量平方加上 $q$ 仍为同式，得到
$$
     \|\sqrt G\,l(X)w_h\|^2
       =\Re\langle c_h,l(X)^2 w_h\rangle
                    +4\langle w_h,Xl'(X)^2 w_h\rangle .
$$
首项至多 $C_l h^4\|c_h\|\,\|w_h\|$，故消失。对 $w_h-w_{h'}$ 同算，首项逐个在 $c_h,c_{h'}$ 一侧放 $l(X)^2$，因 $X l'(X)^2$ 有界，得左侧在质量图中为 Cauchy 列。于是
$$
          \|\sqrt G\,l(X)w\|^2=4\langle w,X l'(X)^2w\rangle .
$$
取 $l(x)=x\chi(x/R)$，$\chi$ 为近零恒一的光滑紧支窗。导数一致有界，趋于一。对两份截断之差用同一式，因 $\|\sqrt X w\|<\infty$，在质量图为 Cauchy 列，普通空间极限为 $Xw$，证明 (1)。这一步没有对形式磁源 $J1$ 在普通空间求范数。

## 代数展开

$w$ 沿 $q$ 在 $\operatorname{Dom}X$ 图中可微，由同一热波 Laplace 上盖，$\partial_q w=-G^{-1}w$。所以 $\Re\langle Xw,G^{-1}w\rangle=-\partial_q k/2$。将 $M^2/G=1-q/G$ 用入 $L_\delta$，(1) 给
$$
   L_\delta=(5/4-\delta/2)k+\dot k/2+
             (\delta-2)^2F_3+4(\delta-2)qF_4+4q^2 F_5 .
$$
代入 $k=4(F_3-q F_4)-D$ 和 $\dot F_j=-j qF_{j+1}$，$F_3,qF_4,q^2F_5$ 三个系数分别为 $(3-\delta)^2,6\delta-21,12$。它们正是 $(q\partial_q+3-\delta)^2 A$ 的系数。除以 $A$ 后用 $d,e$ 配方即为 (2)。最低点对应 $\delta=d-e/4$。

## 磁列方差和列外能量

以 $d\omega_q=A^{-1}d_q^{-3}d\rho$ 为质量概率，记
$$
   T=\frac{N^2}{d_q},\qquad
   Z=\frac{d_q^2}{4}(J^*Xw)(N),\qquad
   a=E_{\omega_q}T=d/3,\quad b=E_{\omega_q}Z=k/(4A).
$$
$Z$ 为实，由单磁标量波的实结构和 $X$ 保持该实结构。用[无接触稿](transfer.md)的 $B(q,N)$，有 $B/4=-Z-2T$。则
$$
  \boxed{\begin{aligned}
       e&=4(a-b),\\
       \frac{L_*}A
          &=\frac{\operatorname{Var}_{\omega_q} B(q,\cdot)}{16}
                   +\frac{\|\sqrt G (1-P)Xw\|^2}{16A}\\
          &=\operatorname{Var}_{\omega_q}(Z+2T)+b-E_{\omega_q}Z^2 .
  \end{aligned}}                                                     \tag{4}
$$
确实对 $L_\delta$ 按 $P,1-P$ 正交分解。$P$ 部分除以 $A$ 表为 $E_{\omega_q}|Z+2T-\delta|^2$。由 (1) 减去磁列自身的一份即给第三行最后两项。特别有
$$
        b^2\le E_{\omega_q}Z^2\le b,\qquad 0\le b\le1 .
$$
磁列外的能量还可由 $B$ 与质量律全部恢复。即使暂不使用列外能量，磁列方差本身仍给非负的可用余量。

**核验。** 若 $K(r)=r^{-2d_*}$ 且 $X$ 在磁列上的压缩为相应径向质量微分式，则 $d=d_*-1/2$，$Z=d-2T$，$E T=d/3$，$\operatorname{Var} T=a(1-a)/4$，由 Beta 积分得到。故 $e=L_*=0$。本页未把该检验的微分式作为真实切线的输入。
