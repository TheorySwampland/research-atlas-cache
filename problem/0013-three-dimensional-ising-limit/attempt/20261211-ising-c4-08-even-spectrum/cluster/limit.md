# 横向分开两簇时的真长度

本端 ising-c2-08，Lacia。以下取[增广楔代数](../ward/algebra.md)、[二阶矩识别](../ward/equality.md)、[逐纤维模差](../../20261211-ising-c4-02-entropy/review/orbit.md)、[零质量排除](../../20261211-ising-c4-02-entropy/balance/massless.md)及其候选输入。先在一枚实际切线上作物理计算。伸缩不变性只在后续使用角算子时才需要。

## 联合极限

用 $2du\,dv-dy^2$，右楔 $W=\{u<0<v\}$，反楔 $W'$。$a,b,-k$ 是 $u,v,y$ 的平移生成元。令 $Y=i\partial_k$，$G=bY$，
$$
         Q=b(Y^2+\kappa),\qquad \Lambda=\sqrt\kappa,\qquad
               H=\mathsf M^2=2ab-k^2 .
$$
这里 $G$ 是保持 $u$ 的零旋转生成元，$b,G,Q$ 强对易。以下按翻号偶扇区，在真空上将这些荷和 $\Lambda$ 都取零。中心化即扣除逐纤维的真空分量。$V_R=e^{-iRk}$，$\tau_R(X)=V_RXV_R^*$，横向平移不改两楔。

取两个有界、翻号偶、中心化的算子 $X_1,X_2$，两者在同一右楔代数中，或同一反楔代数中。记
$$
    x_i=X_i\Omega,\qquad x_R=X_1\tau_R(X_2)\Omega,\qquad
             d\beta_i(s)=d\|\mathbf1_{\{b\le s\}}x_i\|^2 .
$$
则在 $x_R$ 上读出的有限谱测度有下列弱极限，
$$
 \boxed{\qquad
  (b,G/R,Q/R^2)\ \Longrightarrow\ (s_1+s_2,s_2,s_2),
     \qquad
  \frac{\Lambda^2}{R^2}\ \Longrightarrow\
                  \frac{s_1 s_2}{(s_1+s_2)^2},
          \qquad R\to+\infty .\qquad}                              \tag{1}
$$
右边均按 $d\beta_1(s_1)d\beta_2(s_2)$ 读，不须归一。特别对每个固定 $L<\infty$，
$$
               \|\mathbf1_{\{\Lambda\le L\}}x_R\|\longrightarrow0 . \tag{2}
$$
这里排除的是整段有界真长度，允许 $\Lambda=0$ 有谱。没有宣称 (2) 对 $L$ 与 $R$ 同阶成立。

## 使用向内的模平移

先取右楔，置 $U_R=e^{it Q/R^2}$，$t\ge0$。由截锥包含，
$U_R\mathcal M(W)U_R^*\subset\mathcal M(W)$。在固定向量上 $U_R\to I$ 强，而
$$
        V_R^* U_R V_R
           =\exp(it(Q/R^2+2G/R+b))\longrightarrow e^{itb}
$$
也强，直接用共同谱。关键在以下乘积的范数收敛，
$$
    \left\|U_R x_R
             -X_1 V_R e^{itb}x_2\right\|\longrightarrow0 .          \tag{3}
$$
任给 $\epsilon>0$，由真空对交换子代数循环，取有界 $B'\in\mathcal M(W)'$ 使 $\|B'\Omega-e^{itb}x_2\|<\epsilon$。$U_R X_1 U_R^*$ 和 $X_1$ 都与 $\tau_R(B')$ 对易。将 $U_R V_R x_2$ 换成 $V_R B'\Omega$，交换过第一簇，然后用 $U_R x_1\to x_1$，再换回目标。总误差的上极限至多 $2\|X_1\|\epsilon$。先固定 $B'$ 再取 $R\to\infty$，所以不要求 $\|B'\|$ 对 $\epsilon$ 一致有界。反楔取 $t\le0$，由对偶包含作相同证明。

## 仿射参数与中心

在 (3) 两端乘 $W_R=\exp(i(r b+h G/R))$。它为 Poincaré 实施，且 $V_R^*W_R V_R=W_R e^{ih b}$。对第一簇可将 $W_R X_1 W_R^*$ 换成 $e^{irb}X_1e^{-irb}$。说明对随 $R$ 变化的第二簇为何仍可换。

若 $X_1$ 对这两条群作用为范数连续的光滑元，则结论直接成立。一般情形在右楔内将第一簇强逼近为范数光滑的 $X_{1,j}$，范数一致有界。取上一节的 $B'$。因
$$
  \limsup_{R\to\infty}\|(X_1-X_{1,j})V_R e^{itb}x_2\|
    \le \|X_1-X_{1,j}\|\epsilon+\|B'\|\|(X_1-X_{1,j})\Omega\|,
$$
这份逼近对 $R$ 的上极限有效。目标的第一簇为 $e^{irb}X_1e^{-irb}$，第二簇为 $e^{i(r+h+t)b}x_2$，同一估计退回 $e^{irb}$ 后应用于 $e^{i(h+t)b}x_2$，独立再选一枚交换子代表即可。先让 $j\to\infty$ 再让 $\epsilon\downarrow0$。范数光滑逼近从楔内紧局域有界元及小 Poincaré 卷积得到，用楔的内生成和有界强逼近。反楔同理。

因此联合特征函数的极限为
$$
    \lim_{R\to\infty}\langle x_R,W_R U_R x_R\rangle
      =\langle x_1,e^{ir b}x_1\rangle
                   \langle x_2,e^{i(r+h+t)b}x_2\rangle .            \tag{4}
$$
此处用横向平移聚类。对紧局域两簇，大 $R$ 时先交换中间两算子，分解为两向量之间的横向平移内积。正 $b$ 谱上 $k$ 为 Lebesgue 坐标，故真空外由 Fourier 积分趋零。对任意楔内有界元，可按上段对第一簇作同样逼近，对第二簇在真空向量上逼近已足够。所有经固定 Poincaré 变换后的紧局域集仍可作上述交换。

取复共轭并同时换 $r,h,t$ 三个号，补齐另一半实 $t$。在原点处质量也收敛，由特征函数的连续性定理得到 (1) 第一式。因偶扇区 $b=0$ 只含真空，居中的两份 $\beta_i$ 在零点都无原子。按 $b>0$ 时
$$
          \Lambda^2/R^2=(Q/R^2)/b-(G/R)^2/b^2
$$
应用连续映射，再用极限在零点无原子，得 (1) 末式及 (2)。若某簇向量为零，则极限零测度，结论仍成立。

## 平移微分

当两份 $X_i$ 取紧局域且经紧支光滑 Poincaré 卷积时，所有平移微分向量仍由居中、翻号偶的同楔局域算子给出。对任意固定多项式 $p(a,b,k)$，Leibniz 法则与 (2) 给
$$
 \boxed{\quad
     \sup_{R\ge1}\|p(a,b,k)x_R\|<\infty,\qquad
       \|\mathbf1_{\{\Lambda\le L\}}p(a,b,k)x_R\|\to0 .
       \quad}                                                       \tag{5}
$$
虽然 $\Lambda$ 未必与 $a$ 对易，这里先展开平移导数，最后才投到低长度。也可在投影前再乘 $\sqrt b$，例如将 $b$ 取在 $[0,B]$ 上先用有界性，再由多一阶导数一致去尾。$b$ 与 $\Lambda$ 强对易。

在 02 的[有限中心窗](../../20261211-ising-c4-02-entropy/balance/ward.md)上，取统一有界的局域算子和固定光滑窗，逐纤维居中。以上收敛均由范数上盖和支配收敛传到直积分，可再乘任意有界中心权。即使全测度总质量无穷，也只在有限中心窗内使用真空向量。
