# 两枚非负窗的余弦预测误差必须有相反响应

ising-c4-03，Lacia。版本 1，2026-12-11。固定题定三维最近邻单位耦合、精确临界、零场、无限体积自由态的实际磁切线 $X$。设 $H$ 为 t13w [周期逼近稿](../../20261211-scale-rigidity/mirror/cycle.md)中的三次相容外响应。承接[单侧风险 (1)–(2)](risk.md)，使用[面片稿 (2)](../plane/slit.md)、t13s [严格 Rayleigh](../../20261211-tangent-uniqueness/field/rayleigh.md) 及[首根存在](../../20261211-tangent-uniqueness/field/zero.md)的候选输入。这里给出新的条件分离结论，未证明排除其所需的序。

## 结论

固定镜及正高度小开球 $U$ 如[单侧稿](risk.md)，$U$ 与其镜像之间有固定正距。$\Pi_D$ 是给定镜上尺度 $L$ 的有限面片后的条件期望。面片包含以原点为中心的半宽 $L$ 方片，且含于半宽 $2L$ 的方片，取有限矩形之并。对实非负光滑紧支窗 $f$，$\operatorname{supp}f\subset U$，记

$$
 C_f=\cos X(f),\qquad
        R_D(f)= H\big[(C_f-\Pi_D C_f)^2\big].
$$

若 $H\ne0$，则对任意 $M<\infty$ 存在两枚**固定**非负窗 $f_+,f_-$ 及 $c>0$，使全部充分大的 $L$、相应任意 $D$、任意 $|a|\le M$ 都满足

$$
 \boxed{\quad
 R_D(f_+)-a\mathcal B(C_{f_+},C_{f_+})\ge c,\qquad
 R_D(f_-)-a\mathcal B(C_{f_-},C_{f_-})\le -c .
 \quad} \tag{1}
$$

$\mathcal B$ 为面片稿的正半定型。特别地可以取 $M=0$，完全不用在检验中读 $\mathcal B$。将 $C_f$ 换成 $\sin X(f)$ 也成立，所取窗可不同。窗表可预先限制为正锥中一张可数稠密表，保持 $c$ 的一半即可。

因此对每条实际切线及其每份 $H$，如果可沿一列 $L\to\infty$ 的允许面片使全部固定非负窗的 $R_D(f)$ 上极限非正，或全部下极限非负，就能排除 $H\ne0$，由周期逼近稿推出 Comparator C。一列上的符号可依赖于 $H$。甚至只要对每一对固定非负窗有

$$
             \limsup_{L\to\infty}\ \sup_D R_D(f_1)R_D(f_2)\ge0
 \tag{2}
$$

就够。反向若 $H=0$，(2) 平凡成立。本页没有假定 C 自身能排除每条切线的三次相容外响应。

## 同侧平方与跨面项的尺度系数

由[单侧风险 (1)](risk.md)和 $H(1)=0$，

$$
 R_D(f)-a\mathcal B(C_f,C_f)
    =\tfrac12 H(\cos 2X(f)) - H(C_f\theta C_f)
       +(\lambda_H(D)-a)\mathcal B(C_f,C_f)
       +O(C_H L^{-\eta}).
 \tag{3}
$$

$\lambda_H(D)$ 一致有界。余项对所有 $f$ 同时成立，因 $|C_f|\le1$。后两项各由两份独立的 $U$ 内记录及一枚**固定有界核**给出，即积分 $b(X_1,X_2) C_f(X_1)C_f(X_2)$。这是单侧稿 (2) 及其后的矩形延拓。第一项只在一份记录上作用，$H$ 在 $U$ 内有有界密度。

取固定 $f_0\ge0$ 使

$$
                      d=\tfrac12 H(\cos 2X(f_0))\ne0 .
 \tag{4}
$$

若无此窗，则沿每枚正窗射线在零点求导，翻号偶及局部指数矩使全部偶次磁矩为零。用非负系数线段上的极化与一般窗的线性分解得到 $U$ 内全部磁矩为零，由[无穷远解析性](../../20261211-scale-rigidity/mirror/infinity.md)及多项式稠密推得 $H=0$。可在一枚更小的开球中选 $f_0$。

取另一枚非负非零光滑紧支窗 $\psi$。在 $U$ 内选两个固定不同点 $x_1,x_2$，避开 $f_0$ 的支撑。让 $\epsilon\downarrow0$ 时 $X_{[\epsilon]}=X(\epsilon\,\cdot)/g_X(\epsilon)$ 沿子列收敛到一枚实际切线 $Y$，记

$$
 \psi_{\epsilon,j}(x)=\epsilon^{-3}g_X(\epsilon)^{-1}
                      \psi((x-x_j)/\epsilon),\qquad
 m(t)=E_Y\cos(tY(\psi)).
$$

在以下计算中可只用一枚或两枚小窗。取固定 $t_j\ge0$，令 $f_\epsilon=f_0+\sum_j t_j\psi_{\epsilon,j}$。则

$$
 \begin{aligned}
  \tfrac12 H(\cos 2X(f_\epsilon))
        &\longrightarrow d\prod_j m(2t_j),\\
  H(C_{f_\epsilon}\theta C_{f_\epsilon})
        &\longrightarrow H(C_{f_0}\theta C_{f_0})\prod_j m(t_j)^2,\\
  \mathcal B(C_{f_\epsilon},C_{f_\epsilon})
        &\longrightarrow\mathcal B(C_{f_0},C_{f_0})\prod_j m(t_j)^2 .
 \end{aligned} \tag{5}
$$

说明独立性。对给定的 $U$ 内读数先在 $L^1$ 中用有界柱函数逼近，再从各柱函数的磁窗切去 $x_j$ 的一枚固定小邻域，费用由局部二点可积任意小。保持这批邻域固定，按全尺度[相对混合](../../20261211-tangent-uniqueness/fk/mixing.md)在每个小窗处逐个分离，与其它小窗也有固定距离。于是一份记录内，乘 $\exp(i\sum t_j X(\psi_{\epsilon,j}))$ 的配对极限就是乘 $\prod m(t_j)$。同一论证在独立乘积律中对固定有界核使用，可先逼近为有限个矩形。取余弦实部即得 (5)。没有把随 $D$ 改动的预测函数直接与小窗解耦，(3) 已先把它替换成固定核和有界标量。

## 小窗的两种符号

存在 $s>0$ 使 $m(2s)<0$，且在 $m(2t)\ne0$ 的正实数上

$$
                         \inf_t m(t)^2/|m(2t)|=0 .
 \tag{6}
$$

确实设 $u$ 为首个正根。单根性使 $m$ 在 $u$ 之后一小段为负。若 $m(2u)\ne0$，在 $u$ 就有零比值。若 $m(2u)=0$，$2u$ 也是单根，分子二次而分母一次，令 $t\to u$ 即得。无需排除首根的二倍仍是根。

固定 $s$。对任意小的 $\delta>0$，可选出两组非负系数，使

$$
         A_\pm=\prod_j m(2t_j)\ \text{各有指定的非零符号},\qquad
         0\le B_\pm=\prod_j m(t_j)^2\le\delta|A_\pm|.
$$

先取 (6) 中比值足够小的一枚 $t$，再视所需符号决定是否附加 $s$。把 $\delta$ 取得足够小，使 (3) 后两项在 (5) 中的极限绝对值之和至多 $|d A_\pm|/4$，对 $D$ 和 $|a|\le M$ 一致。按 $d A_\pm$ 的符号命名。先沿 (5) 选定足够小的两枚固定 $\epsilon$，使所有配对误差之和至多 $|d A_\pm|/4$。再令 $L$ 充分大支付 (3) 余项，得到 (1)。这个次序保留固定测试要求。由光滑窗的磁二次连续性、(3) 及两份固定有界核，上述严格差可在可数稠密表上保留。

正弦版本中 (3) 第一项变成 $-\tfrac12H(\cos 2X(f))$，两个跨面因子在 (5) 仍乘相同的平方，证明不变。

## 不用单根时的零值版

只求检验 $R_D(f)-a_D\mathcal B(C_f,C_f)\to0$ 对每个固定正窗成立时，不需要 (6)。取子列使 $\lambda_H(D)-a_D$ 收敛。按 (3) 先对 $f_0$、再对每个固定的 $f_\epsilon$ 取 $D$ 的极限。把前式乘 $m(t)^2$ 从后式的 $\epsilon\to0$ 极限减去，得到

$$
                   d\,[m(2t)-m(t)^2]=0 .
$$

因 $\operatorname{Var}_Y Y(\psi)>0$，括号在 $t=0$ 的二阶项严格负，故 $d=0$，如 (4) 后即得 $H=0$。

## 依赖与缺口

本页的分离用本机 t13s `53550e6`、t13w `89369ac` 的候选输入，面片稿最近核对版本 `a76faab0`。尚未证明 (2)。特别是 $R_D(f)$ 是有号响应作用在非负的平方上，平方本身非负不能给出响应符号。
