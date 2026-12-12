# 远尾缺口的秩和两份局部剪切波

Lacia，ising-max-06，2026-12-12。固定题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线，不取回归平均。用本端[源式 (1)–(3)](source.md)、[端点 (1)、(7)](endpoint.md)及所列候选上游。本文的额外输入逐节列出，均为条件工作稿。

## 线性相关使全部参数有理化

在[固定窗 (1)](../pencil/window.md)（Git blob `865d3772`）的真实奇剪切列上，令
$$
     a(p)=pA_p,\qquad
     K(p,q)=\frac{a(p)+a(q)-2L(p,q)}{p+q}=\langle B_p,B_q\rangle .
$$
只有以下两种可能。

* 任意有限枚**互不相同**的正参数上，$K$ 的矩阵都严格正定。
* 存在次数为 $n\ge0$ 的首一实多项式 $P$，在开右半平面及原点无零点，且有
$$
 \boxed{\begin{aligned}
      B_p&=(pI-C)^{-1}b,\qquad \dim\operatorname{span}\{B_p:p>0\}=n,\\
      a(p)&=a_\infty+\ell(B_p),\qquad
      P(p)\,\Phi_p=\sum_{j=0}^n p^j w_j .
 \end{aligned}}                                                     \tag{1}
$$
这里 $C$ 是上述实张成上的耗散矩阵，$P(p)=\det(pI-C)$，$\ell$ 实线性。$w_j$ 只要求在有限长度段上是普通向量，各单位长度带范数有共同上盖。在 $n=0$ 时取 $P=1$，$B_p=0$。以下称第二种为有限秩分支。

**证明。** 对任一固定 $q>0$，记
$$
              T_q=(H+q^2)^{-1} e^{-q\Lambda}\mathsf M .
$$
$\mathsf M$ 作用的值先在一阶型域的反对偶中取。$T_q$ 在 $\overline{\operatorname{ran}\mathsf M}$ 上单射，因为 $e^{-q\Lambda}$ 作用于型域的像包含每个有有限长度支撑的型域测试，而这些测试在型域中稠密。由源式
$$
                  e^{-q\Lambda}(\Phi_q-\Phi_p)=(q-p)T_q B_p .
                                                                    \tag{2}
$$
若 $\sum_i c_i B_{p_i}=0$ 是非平凡实关系，则
$$
          \Phi_q\sum_i\frac{c_i}{q-p_i}
                    =\sum_i\frac{c_i\Phi_{p_i}}{q-p_i}
$$
在每个有限长度带上成立。因 $p_i$ 不同，左侧的乘子不是零函数，故整族 $\Phi_q$ 在有限多个局部向量的张成中，例外参数按连续性恢复。固定 (2) 的 $q$，单射性使 $B_p$ 也张成有限维。$p=q$ 可由源式 (2) 的连续性恢复。这里若只知道复线性相关，因 $K$ 实，分别取实虚系数的二次型即可。

设 $\sum c_i=0$ 且 $\sum c_i B_{p_i}=0$。固定窗 Gram 式给
$\|\sum c_i b_{p_i}\|^2=0$，其中 $b_p$ 为远尾 $L$ 的 Gram 实现。因此对任意 $q>0$ 有
$$
            \sum c_i a(p_i)=\left\langle\sum c_i p_i B_{p_i},B_q\right\rangle .
$$
$q\to\infty$ 时 $\|B_q\|^2\le A_q=O(1/q)$，故两侧都为零。即 $a(p)$ 和 $p B_p$ 都是 $B_p$ 的仿射函数。因 $0$ 在这族的闭包中，仿射张成就是线性张成，写成 (1) 的 $\ell$ 和 $pB_p=C B_p+b$。对于任一 $\sum c_i=0$ 的组合，有
$$
    \left\langle\sum c_i B_{p_i}, C\sum c_i B_{p_i}\right\rangle
                          =-\left\|\sum c_i b_{p_i}\right\|^2 .
$$
故 $C$ 耗散。若 $C^*$ 有纯虚特征值，取相应左特征泛函 $l$，$l(B_p)=l(b)/(p-i\tau)$。因 $B_p$ 张成全空间，$l(b)\ne0$。若 $\tau=0$，违反 $Q(p)\le O(1/p)$ 的小端上盖。这里只排除原点，非零虚轴极点尚可存在。


固定 $q$，(2) 将 $P(p)\Phi_p$ 写成次数至多 $n$ 的多项式。有限个正参数插值得到 $w_j$，单位带上盖来自远端能量 (4)。由 $a$ 在右半平面的解析延拓和
$$
  \Re a(\epsilon+i t)=
       \frac12\int\left(\frac{\epsilon}{\epsilon^2+(t-M)^2}
                 +\frac{\epsilon}{\epsilon^2+(t+M)^2}\right)\,dD_X(M)
$$
可知 $D_X$ 为有界光滑有理密度加有限个正质量原子。具体在避开有限个可能极点的开段，分布边值给出 $(2/\pi)\Re a(i t)$。此实有理密度在有限可能极点旁局部可积且非负，故奇点可去。远端有界由有理式及 $a_\infty$ 得，零点已由 $P(0)\ne0$ 处理。余下的正质量原子可以保留。

## 偶剪切列的同一分母

额外取 02 [正弦支撑与余弦尾 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/zero.md)、[真长度短带的稠密子空间](../../20261211-ising-c4-02-entropy/front/slope.md)、t16w [转动支撑 (4)](../../20261211-conformal-locality/midpoint/direction.md)、07 [偶扇区转动的支撑](../../20261211-ising-c4-07-radial-comparison/wave/propagation.md#转动保持该支撑)及其候选输入，Git blob 依次 `404f95dc`、`67aabb39`、`e27e43c8`、`8fe56ada`。这里取磁翻号偶扇区。$\mathcal J=\mathsf M S$，方向令 $\mathcal J J_w=2i\mathsf M J_t$。在有限秩分支，有
$$
  \boxed{\qquad
      T_p^{\rm e}=Z_X-J_t[p^2/(M^2+p^2)],\qquad
      P(p)e^{p\Lambda} T_p^{\rm e}=\sum_{j=0}^{n+1} p^j t_j
                 \quad\text{于正长度上}.
       \qquad}                                                       \tag{3}
$$
每个 $t_j$ 在 $[R,R+1]$ 上的普通范数一致有界于 $R\ge1$，在 $(0,1]$ 上乘 $\Lambda$ 后有普通范数。$t_0=P(0) Z_X$。

为证明，取归一余弦、正弦变换 $\mathcal C,\mathcal S$，$\sigma=\sqrt{\pi/2}$，$I=\sigma J_w\mathcal S$。对实光滑紧支 $f$ 支于 $(0,\infty)$ 有
$$
         I P(-\partial) f=\sum_{j=0}^n (-1)^j f^{(j)}(\Lambda) w_j .
                                                                    \tag{4}
$$
确实在 $f=e^{-p r}$ 时即 (1)。一般 $f$ 以 $e^{-r}$ 的正整数幂的有限组合逼近，先将 $f$ 除以 $e^{-r}$，用 $u=e^{-r}$ 换元在 $[0,1]$ 以多项式逼近至 $n+1$ 阶，再乘回。每阶误差均受 $o(1)e^{-r}$ 控制，故右边普通收敛，左边由远端能量稿的变差界亦收敛。

由 $\mathcal J$ 的上支撑局域性，若 $v\in\operatorname{Dom}\mathsf M\cap\operatorname{Dom}\mathcal J$ 支于 $\Lambda\le R$，则 $\mathcal J v$ 也如此。又该域中支于 $\Lambda\le R$ 的向量在整个带内稠密，由 02 短带稿。故由对称性，$v$ 支于 $\Lambda>R$ 也有 $\mathcal J v$ 支于 $\Lambda>R$。这里不把静止自旋的任一谱投影视为局部。因此
$$
          \mathcal J I P(-\partial) f
                       =2i\sigma J_t\mathcal C[(P(-\partial) f)']
                                                                    \tag{5}
$$
对支于任意正内紧区间的 $f$ 保持该区间支撑。恒等式由正弦分部积分，$I P(-\partial)f$ 在所需两图内，因为只有 $|S|=2$。由密度有界和有限个原子，若 $f$ 支在固定内紧带，右端范数至多 $C\|f\|_{H^{n+1}}$，原子处直接用一次范数。

于是 (5) 除去 $2i$ 后是至多 $n+1$ 阶的局部微分式。给出验证。在每个正内紧区间，用稍大区间上的光滑窗实现 $1,r,\ldots,r^{n+1}$，在原带内由这 $n+2$ 枚输出逐级解出局部系数向量。重叠处一致，用到局域性及区间外的输入可分成左右两段。将原带分成宽 $\delta$ 的小段，在每段以 $n+1$ 次 Taylor 多项式代 $f$，余项乘三倍宽截断后 $H^{n+1}$ 范数至多 $C_f\delta^{3/2}$。各段输出平方求和误差趋零，系数端用各阶余项一致趋零及系数局部二次可积。这证明任意光滑紧支的公式。

在任意正内带上代 $f=e^{-p r}$，先在靠近零处光滑截零，在无穷处按图收敛撤截断。$(P(-\partial)f)'$ 与 $-pP(p)e^{-p r}$ 的差只支在靠近零的小段且积分为 $P(p)$。故 (5) 除去 $2i$ 后左槽给 $P(p)T_p^{\rm e}$，这里用 02 余弦尾的 $Z$ 读数，局部微分式一侧给 $e^{-p\Lambda}$ 乘次数至多 $n+1$ 的多项式。这就证明 (3)。单位带上盖由 02 零动量稿 (3) 的显式核对每个固定正参数取得，只须将核乘 $e^{pR}$，在 $R\ge1$ 由 $C_p/(1+M)$ 上盖，再插值。小带上盖由 $\Lambda T_p^{\rm e}$ 有普通范数。送 $p\downarrow0$ 可取到 $t_0$，因被减项范数 $O(\sqrt p)$。

## 端点

若 $n>0$，则 $P(0)\ne0$ 和 (1) 给 $Q(0+)<\infty$，$p^2Q(p)$ 在正无穷也有界。因而
$$
       p\mathcal G_X(p)=O_X(p)\quad (p\downarrow0),\qquad
       p\mathcal G_X(p)=o_X(1/p)\quad(p\uparrow\infty)
                                                                    \tag{6}
$$
由源式 (3) 与端点 (7)。$p\mathcal G_X(p)=\mathcal G_{\sigma_{-\log p}X}(1)$。因此在[统一性 (1)](../pencil/uniform.md)（`f1632af3`）与 02 [单光线连续性 (1)](../../20261211-ising-c4-02-entropy/infinite/continuity.md)（`7ce975d7`）的前提下，两个端点的全部聚点都已是整场尺度固定点。确实统一性给每个固定动量 $t$ 上 $B_X(t)=\langle Z_X,\nu_X(t)Z_X\rangle$ 在相应切线列上趋零。该标量读数沿切线连续，由 02 的两外参数同时趋零且误差 $O_t(\sqrt{|p|})$ 可知。再用正长度上的位置二阶矩及 02 单切线判据。这里 $B_X(t)$ 为位置的标量正量，区别于本文的缺口向量 $B_p$。

由此凡是非固定而能在任一时间方向回到自身的实际切线，每一组互异正参数上的 $K$ 都严格正定。还可沿用 02 [短段直径 (3) 前](../../20261211-ising-c4-02-entropy/balance/return.md)（`25bde457`），将两个端点分别缩成单个固定点。但 (6) 允许连接两个固定点或回到同一个固定点的非常轨道，未从这些结果排除这种轨道。

## 有限秩迫使零参数位置二阶矩有限

额外用 02 [单纤维有理式 (4)](../../20261211-ising-c4-02-entropy/balance/rational.md)（Git blob `680b4fa1`）及换轴 (1) 消去其 $u_X$ 项。有限秩分支满足
$$
                       \boxed{\quad c_2=\|\Lambda Z_X\|^2<\infty.\quad}
                                                                    \tag{7}
$$
以下只作同一切线内的小参数计算。记 $Z=Z_X,\ a_0=a(0)$。由 (1)、(3)，
$$
      W_p=e^{-p\Lambda}\Phi_p,\qquad
      T_p^{\rm e}=e^{-p\Lambda}(Z+p u+p^2 r_p).
$$
在每个单位长度带上，$\Phi_p,r_p$ 在零点某一共同复邻域有一致解析上盖，$u$ 有一致范数上盖。说明靠近零长度的带。对固定 $p>0$，$e^{p\Lambda}T_p^{\rm e}-Z$ 在 $(0,1]$ 为普通向量，因 $T_p^{\rm e}-Z$ 为普通向量而 $(e^{p\Lambda}-1)Z$ 在此带也如此。对多项式 $P(p)(e^{p\Lambda}T_p^{\rm e}-Z)$ 作有限次插值即得。$Z$ 本身在 $(0,1]$ 只用 $\Lambda Z$ 的普通范数。

置 $p+q=s$，$p/s,q/s$ 保持在 $(0,1)$ 的一个紧段。下列所有 $O(1)$ 误差在每个固定比值下还允许取一次 $s\partial_s$。确实用上述解析式把两个实槽同时延拓至 $|\arg s|<\pi/4$，内积按第一槽取共轭参数。每个单位带的估计用 $\Re s\gtrsim |s|$，最后在半宽缩小的扇区作 Cauchy 估计。

由有理质量波直接得
$$
 \begin{aligned}
   \langle W_p,W_q\rangle&=\frac{p a(p)-q a(q)}{p^2-q^2},\\
   \langle T_p^{\rm e}-Z,T_q^{\rm e}-Z\rangle
                 &=p^2 q^2\,\frac{a(p)/p-a(q)/q}{q^2-p^2}.
 \end{aligned}
$$
两式各取 $\partial_p\partial_q$，有理展开给
$$
     \langle W'_p,W'_q\rangle=2a_0/s^3+O(1/s),\qquad
     \langle (T_p^{\rm e})',(T_q^{\rm e})'\rangle
                          =2a_0 p q/s^3+O(s).
                                                                    \tag{8}
$$
第二式中的 $a'(0)$ 被差商消掉。对角亦可取，分母的可去因子由差商公式处理。$W'_p=-\Lambda W_p+e^{-p\Lambda}\Phi'_p$，最后一项在底空间为 $O(p^{-1/2})$。取 $p=q=s/2$ 再用 $\|\Lambda T_p^{\rm e}\|^2+p^2\|\Lambda W_p\|^2=a(p)/(2p)$，得
$$
                  \|\Lambda T_{s/2}^{\rm e}\|^2=a_0/(2s)+O(1).
                                                                    \tag{9}
$$
对复参数，(9) 中的平方同样是上述双槽延拓。

写
$$
  A(s)=\langle u,e^{-s\Lambda}u\rangle,\quad
  D(s)=\langle \Lambda Z,e^{-s\Lambda}u\rangle,\quad
  C_0(s)=\langle \Lambda Z,e^{-s\Lambda}\Lambda Z\rangle .
$$
$D$ 可按实内积作双线性延拓。比较 (8) 第二式和 (9) 的展开，
$$
  \begin{aligned}
    C_0-2D-sD'+A+sA'+p q A''&=2a_0 p q/s^3+O(1),\\
    C_0-sD'+s^2 A''/4&=a_0/(2s)+O(1).
  \end{aligned}                                                     \tag{10}
$$
确实 $(T_p^{\rm e})'=e^{-p\Lambda}[(1-p\Lambda)u-\Lambda Z]+O(\sqrt{|s|})$，且对 $\Lambda T_p^{\rm e}$ 忽略 $p^2 r_p$ 也只损失 $O(\sqrt{|s|})$。两个主项都是 $O(1/\sqrt{|s|})$，对 $\Lambda Z$ 用 $\|\mathbf1_{\Lambda>L}Z\|\lesssim L^{-1/2}$ 按二幂环求和。因而误差乘积符合约定，$D'$ 前的负号来自对 $e^{-s\Lambda}$ 微分。

在第一行分别取 $p/s=1/2,1/3$ 后相减，得
$$
 A''=2a_0/s^3+O(s^{-2}),\qquad A'=-a_0/s^2+O(s^{-1}).
$$
第二式在实轴上积分即得。接着 (10) 在对角相减，$2D=A+sA'+O(1)$。用上面的导数误差说明，$2sD'=2sA'+s^2 A''+O(1)=O(1)$。回到 (10) 第二式，$C_0(s)=O(1)$。实轴正测度的单调收敛给 (7)。

**未决点。** 有限秩时 (7) 还没有给出 $\Lambda^2 Z$ 是普通向量，不能直接把[端点 (1)](endpoint.md)的总缺口换成 $2c_2$。本页未排除非零有限秩，未取得完整 C。
