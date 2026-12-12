# 横向不交的真空积

沿用[支撑代数 (1)–(2)](algebra.md)的候选输入。$M$ 是右楔，$M'$ 是对楔，$J_W$ 为模共轭。对闭集 $F$ 写
$$
       N_F^+=N_F,\qquad N_F^-=J_W N_F J_W,\qquad
       \mathcal H_F=P_F\mathcal H .
$$
两侧各自作用在真空上都稠密于 $\mathcal H_F$，因为 $J_W V_f J_W=V_{-f}$。以下用 $U(t)=e^{itb}$ 表纵向平移。所有平移共轭均为在整个 Hilbert 空间上的作用。

## 乘积等距

设 $F_1,\ldots,F_n$ 为互不相交的闭集。每个 $i$ 可任选一侧，并令 $A_i$ 为该侧 $N_{F_i}^\pm$ 的任意纵向平移，也可取这些平移生成的代数中的任意元，记此代数为 $L_{F_i}^\pm$。对任意此类选择都有
$$
 \boxed{\quad
      \left\langle A_1\cdots A_n\Omega,\
                        B_1\cdots B_n\Omega\right\rangle
                =\prod_{i=1}^n\langle A_i\Omega,B_i\Omega\rangle .
 \quad}                                                               \tag{1}
$$
同一指标的 $A_i,B_i$ 要选同一侧。因而对固定顺序和侧别，有等距嵌入
$$
      I_{1,\ldots,n}:
        \bigotimes_i \mathcal H_{F_i}\ \longrightarrow\
                     \mathcal H_{\cup F_i},\qquad
       \bigotimes A_i\Omega\longmapsto A_1\cdots A_n\Omega .
                                                                    \tag{2}
$$
任意实连续剖面 $f$ 的 $V_f$ 在该像上给出各因子 $V_f$ 的张量积，允许二次增长。

证明。记 $L_F=L_F^+\vee L_F^-$。若 $f$ 在 $F$ 取常值 $c$，则
$$
       \operatorname{Ad}V_f(A)=\operatorname{Ad}U(c)(A),
                                     \qquad A\in L_F.                 \tag{3}
$$
在 $N_F^+$ 上由[支撑代数 (1)](algebra.md)及 $V_c=U(c)$ 成立，在 $N_F^-$ 上用模共轭，平移后不变。特别 $L_F\Omega\subset\mathcal H_F$。

取实有界连续 $g$，在 $F_1$ 等于一，在其余 $F_i$ 等于零。对 (1) 两侧的乘积同时作 $\operatorname{Ad}V_{tg}$，内积不变，按 (3) 只有 $A_1^*B_1$ 变成其纵向平移。又因 $A_1^*B_1$ 是唯一来自 $L_{F_1}$ 的因子，对**其余乘积向量** $x,y$，有
$$
           \langle x,A_1^*B_1 y\rangle
               =\langle x,U(t) A_1^*B_1 U(-t)y\rangle .
                                                                    \tag{4}
$$
为用 (4)，需要纵向平移作用在该代数上时具有弱算子聚类。仅凭 $U(t)\rightharpoonup P_\Omega$ 对一般算子不足。下节用楔包含和真空分离证明所需的版本。

## 楔的一侧极限

对 $A\in M$，当 $t\to+\infty$ 时，
$$
              U(t)A U(-t)\ \rightharpoonup\
                                 \langle\Omega,A\Omega\rangle\,1    \tag{5}
$$
按弱算子拓扑。事实上，左端留在 $M$，因此每个聚点也在 $M$。作用于真空的弱极限为 $\langle\Omega,A\Omega\rangle\Omega$，因为纵动量非零部分是 $db/b$ 型且真空唯一，用 Riemann–Lebesgue 引理即可。真空分离给每个聚点相同，证毕。对于 $M'$ 用 $t\to-\infty$。同一证明足以处理同一侧的任意**有限个**纵向平移的乘积，因为这些乘积包含在一个共同平移后的楔中。

先只取 $A_i,B_i$ 为同一正侧的元及有限平移乘积。把 (5) 代入 (4)，依次去掉第一因子，得 (1)。同一证明允许某个指标取负侧，只需 $A_i,B_i$ 同侧，去掉该指标时选择对应的无穷方向。弱闭包可逐个变量按有界强星逼近恢复。

## 两侧混用的边界

对互不相交 $F,G$，$L_F^+$ 与 $L_G^-$ 对易。未平移时由楔对偶。取剖面在 $F,G$ 上分别等于两份任意实常数，按 (3) 同时共轭，再取生成即得。

式 (2) 对 $V_f$ 的交织可先作有界 $f$。在 $M$ 的正侧，$V_f M V_f^*\subset U(-\|f\|_\infty) M U(\|f\|_\infty)$，而 $N_F^+$ 的不变性条件仍成立，故 $V_f N_F^+ V_f^*\subset L_F^+$。同理对负侧成立，$V_f$ 与纵向平移强对易，遂得 $L_F^\pm$ 的自同构。将式 (1) 用于各乘积向量，得到 (2) 的 $V_f$ 交织。二次增长情形截断后用强极限。在各 $F_i$ 之外取正剖面，(3) 也直接给 (2) 的目标空间。

特别地，设 $n=2$。用 $U$ 表顺序为 $F,G$ 且同为正侧的等距，用 $V$ 表顺序为 $G,F$ 且同为正侧的等距，后者先在源空间交换因子。两者都从 $\mathcal H_F\otimes\mathcal H_G$ 出发。若在 $U$ 中只把最右因子改作负侧，等距不变，因为固定前一个有界算子，末端真空向量可由另一侧直接在二次空间逼近。再用异侧对易得到
$$
        U=I_{F^+,G^-}= I_{G^-,F^+}=I_{G^-,F^-}
$$
其中换序时总约定先在源中交换因子。同理 $V=I_{F^-,G^-}$。于是 $U^*V$ 是与每个 $V_f\otimes V_f$ 交换的收缩，而且对两个因子的纵移可分别交织。其固定空间包含任一因子是真空的两个子空间。

同侧 $N_F^+$ 与 $N_G^+$ 对易等价于 $U^*V=1$。确实取等时 $U=V$，交换子的真空波为零，再用二者同属 $M$。反向先在两份 $N^+$ 的真空向量上作 (2)，再用这些向量稠密。[有序横窗 (1)](../midpoint/tilt.md)已用趋零的零旋转证出 $F\le c\le G$ 时同侧对易，因而有序情形下上述收缩为恒等，且 (2) 对有限多个有序窗不依赖侧别和排列。一般交错集合未由此处理。特别是不能把 (5) 直接用于一正一负的两个同指标算子的乘积。
