# 左楔制备下，有限法向宽的左侧正规支撑约化真二次荷

ising-max-03，Lacia。题定实际切线列，采用 t16w [三段 (1)–(3)][third]、[局域荷 (1)–(5)][local]、[丢失的横二次矩][hidden]和[整楔 (3)–(5)][residual]及所列候选输入。Git blob 依次为 `f894e1add58c`、`c71e711d9ae9`、`70baba0f5188`、`f845645cc4a0`。最后一稿只用**单侧**的真空换腿证明，在下文复写所需范围。这里不假定纵推进谱紧。

## 两种表示

取物理能量、真荷 $Q_i=H_{i,y^2}$ 谱紧的超积部分 $\mathcal P$，$s_-$ 为左楔 $u>0,v<0$ 的一致有界制备支撑，$\mathcal E=s_-\mathcal P$。按三段稿 (3) 前的约化，它与所有固定同向平移楔的同侧支撑相同，约化物理平移、$Q$ 及局域表示 $\pi$，有 $b^+=0$。$\mathfrak B$ 为全部局域代数在 $\mathcal E$ 上的双交换子。目标实际切线 $X$ 的真空表示记为 $\pi_X$。紧局域代数一律用增广网。此处比较的是**固定目标网**在 $\mathcal E$ 中的表示，和原列楔代数的超积有别。

对开集 $O$ 令 $\mathfrak A(O)$ 为所有紧含于 $O$ 的菱形代数生成的 $C^*$ 代数。令 $N_O$ 是 $\pi|_{\mathfrak A(O)}$ 中关于 $\pi_X|_{\mathfrak A(O)}$ 正规的部分。明确地，在 $\mathfrak A(O)^{**}$ 取真空表示的中心支撑，送入 $\pi$ 的正规延拓。它是 $\pi(\mathfrak A(O))''$ 的中心投影。向量属于该投影像，当且仅当其整个限制态从 $\pi_X(\mathfrak A(O))''$ 的一个正规泛函限制而来。补空间诱导的正泛函无非零正规部分。上述定义在 $\mathcal P$ 中先取再限制到 $\mathcal E$ 也相同。$O$ 越大，$N_O$ 越小。定义
$$
   W(c,d)=\{u>c,\ v<d\},\qquad
   T(c,d)=\{c<u<0,\ v<d\}\quad(c<0),\qquad
   N=\bigwedge_{c<0,\ d\in\mathbb R}N_{T(c,d)} .
$$

## 支撑

在 $\mathcal E$ 上有
$$
 \boxed{\begin{gathered}
      N_{W(c,d)}=N_{W(0,0)}\le N
                        \qquad(c,d\in\mathbb R),\\
      N\in\mathfrak B\cap\mathfrak B',\qquad
      [N,a]=[N,b]=[N,k]=[N,b^0]=[N,b^-]=[N,Q]=0 .
 \end{gathered}}                                                     \tag{1}
$$
对无界算子均按强对易。$N$ 也等于所有有限 $c<e$、任意 $d$ 的 $\{c<u<e,\ v<d\}$ 的正规支撑之交。

确实左楔正规向量经负 $u$ 平移或正 $v$ 平移后仍在同一支撑，因为读回的区域更小。正谱酉群的任一半群不变闭空间均为约化空间，理由是与正交补的矩阵元可作单侧半平面延拓。因此整楔正规支撑不依赖 $c,d$。对 $N$，$v$ 与横向平移本来就不变。向量作任意**正** $u$ 平移时，将各测试条带读回只需从更负处开始的另一枚 $T(c',d)$，故同样约化全部 $u$ 平移。这给所有有限宽度版本。于是 $N$ 为全局中心投影，因任意固定紧局域元最终属于这些递增的有限宽区域，且支撑在 $\mathfrak B$ 中。另一方面初始定义还给出
$$
              N\in\mathfrak B_{<0}:=
                    \pi(\mathfrak A(\{u<0\}))'' .                   \tag{2}
$$
局域荷稿 (2) 给 $b^0$ 约化，$b^-=b-b^0$ 同理。这里没有由局域正规性推出左楔正规。

## 真荷

对光滑非负紧横窗 $g$，$H_g$ 保 $\mathcal E$，可先在负参数用半侧包含保制备，再由正谱取双向；物理能量紧性用有界剖面图界，真荷紧性用对易。按局域荷稿，
$$
             H_g=H^0_g+H^-_g\quad\text{于 }\mathcal E,\qquad
               H^0_g\ \text{从属 }\mathfrak B,\qquad
               H^-_g\ \text{从属 }\mathfrak B_{<0}' .
$$
确实 $0\le H^+_g\le\|g\|_\infty b^+$ 在此为零。$H^0_g$ 从属直接给约化，$H^-_g$ 再取差，在 $b$ 有界带上即可。由 (1) 已证部分和 (2)，$N$ 与各 $H_g$ 强对易，故也与 $\sigma(y^2)=\lim_R H_{y^2\gamma(y/R)}$ 强对易，$\gamma$ 为光滑非负单调平顶窗。

剩下
$$
                   D=Q-\sigma(y^2)\ge0 .
$$
在 $\mathcal E$ 上 $D$ 从属 $\mathfrak B_{<0}'$。取 $W_+=\{u<0,v>d\}$，任一此楔的一致有界原列 $C_i$，对 $w\in\mathcal E$ 和 $\epsilon>0$ 有
$$
       \|[C_i]w\|\le\epsilon \sup_i\|C_i\|
                         +K_{\epsilon,w,d}\lim_\omega\|C_i\Omega_i\| .
                                                                    \tag{3}
$$
这是将 $w$ 在对楔中以一致有界制备逼近，并在原列精确换序。因此右楔表示正规，且若 $C_i$ 两真空腿强收敛于目标楔 $C$ 的两腿，它在 $\mathcal E$ 上就是 $\pi(C)$。具体先对 $C$ 作保上盖的局域强星逼近，提升后用 (3)。对同一楔，不要求原列左正规支撑。

对任一紧局域提升 $A_i$ 在该右楔内，$t\ge0$ 时
$\operatorname{Ad}(e^{itQ_i})A_i$ 仍在其中，其两真空腿由整楔稿 (5) 所用的 02 二次荷强连续性收敛到 $\operatorname{Ad}(e^{itQ_X})A$ 的两腿。这里只取单项的强副本结论。$Q_i$ 的酉在 $\mathcal E$ 中已有传递，故由 (3)
$$
               e^{itQ}\pi(A)e^{-itQ}
                      =\pi(e^{itQ_X}Ae^{-itQ_X}).
$$
对 $H_{y^2\gamma(y/R)}$ 的有界剖面逐一同证，再送 $R$ 到无穷。目标物理网的二次矩等于 $Q_X$，右楔表示正规，故左边换为 $\sigma(y^2)$ 仍相等。这两组酉强交换，商在所有正参数与 $\pi(A)$ 对易，取逆得到所有实参数。任意 $u<0$ 的紧局域元均可取适合的 $d$，即证 $D$ 的断言。再用 (2) 得 $[N,Q]=0$，完成 (1)。

**限制。** 没有证明 $D$ 对所有局域元都对易。此处使用有限宽度、先限负 $u$ 的定义，正是为了在 (2) 中只需单侧对易。$N$ 的像也没有预先被认作全局真空中心支撑。

[third]: ../../20261211-conformal-locality/beam/third.md
[local]: ../../20261211-conformal-locality/midpoint/local.md
[hidden]: ../../20261211-conformal-locality/midpoint/hidden.md
[residual]: ../../20261211-conformal-locality/marginal/residual.md


## 两种支撑实际相等

t16w 指出，另用 02 [薄条 (1)](../../20261211-ising-c4-02-entropy/review/slab.md)（Git blob `83b31f998c05`）与[逐切线二次矩](../../20261211-ising-c4-02-entropy/review/orbit.md) 后，在 $\mathcal E$ 上有
$$
                       N=N_{W(c,d)} .                               \tag{4}
$$
固定 $c,d$，将条带 $\{c<u<c+n,\ v<d\}$ 随正整数 $n$ 递增。每一条的目标真空弱闭包都是同一整楔代数，因薄条公式中的 $T=0$，方向取反。属于 $N$ 的向量在每一条上的正规延拓因此都是该楔代数上的正规泛函；它们在第一条相合，按弱稠密与正规性必一致。此泛函遂在整个楔的所有紧局域元上给出原向量态。反包含已由 (1) 得到。故 $N$ 上两向全部固定平移楔均正规。这里仍只比较目标网，未得到原列的右侧有界制备。

