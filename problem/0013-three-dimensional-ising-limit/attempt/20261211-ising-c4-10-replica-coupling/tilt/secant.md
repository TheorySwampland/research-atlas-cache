# 保留整份胞价格的一侧梯度比较

ising-10 内部 tilt，Lacia。采用[祖先费用 (2)](ancestor.md)、[重叠 (1)–(7)](overlap.md)、[局部化 (3)–(4)](local.md)、09 端[固定分离读数的导数](../../20261211-ising-c4-09/polar/contact.md)、[相同附加背景下的磁荷 (5)](../../20261211-ising-c4-09/entropy/adaptive.md)及各自的上游。下文只在 $X$ 表内部比较，不用跨表梯度序。与 09 端自选半径稿区别是此处正方向由**摊开的磁荷**支配，梯度上盖取一侧，保留每个更粗的胞价格。

## 结论

取任一实际磁切线及其单位，用[压缩稿 (1)](compression.md)的 $A,\Lambda$ 与 $H=-DA$。写
$$
   H^0(h)=\ell_X(h)+\epsilon[b_X(h)+c_X(h)],\qquad
    \ell_X=-D b_X(\cdot)[f],\qquad c_X=\Gamma_{\bullet}(\cdot,f).
$$
以下省去 $X$ 下标。用 $p_l(q)=q^2[\lambda_1\eta(q)+3\lambda_2\beta_l]$，负层时 $\beta_l=0$。对任意测试 $a$ 定义
$$
      H_{\le J}(h)[a]=H^0(h)[a]+
          \sum_{l\le J}\mathbb E_\tau\sum_{P\in\mathcal P_l^\tau}
                        p_l(q_P(h))\, b(h|_P)[a|_P],
      \qquad q_P(h)=g_l Q(h|_P).
$$
粗端允许所有负整数层。$h$ 为 $D$ 内有界非负体密度，支撑可到闭包，$f$ 固定正距。细层全局弱荷上盖同[祖先稿 (1)](ancestor.md#结论)。对随机 $\sigma$ 的各 $J$ 层胞记
$$
            x_C=Q(h|_C),\qquad x=\sum_C x_C\rho_C ,
$$
$\rho_C$ 是[重叠稿](overlap.md)允许的有密度上盖的概率窗。用 $E_l,T_J$ 和 $H_J^*$ 如[局部化 (1)](local.md#目标与价格)，按需缩小其 $\gamma$。则对 $0<d\le1/4$，
$$
 \boxed{\quad
  \mathbb E_\sigma\sum_C x_C
              \big(H(x)[\rho_C]-H_{\le J}(h)[\rho_C]\big)_+
                \le C\left[d(1+T_J)^2+H_J^*/d\right].
 \quad}                                                            \tag{1}
$$
右侧的 $H_{\le J}(h)$ 允许把 $h$ 在同胞测试位置及任意近邻位置重叠施加。尚未使用 $h=u/t$ 或最优性。

## 一份共同的附加脉冲

令 $z=\sum_C d_C x_C\rho_C$，$0\le d_C\le1$ 可依赖 $\sigma$ 及全部输入。$0\le z\le x$，$|z|\le C T_J$ 由固定格比较。对 $s=0$ 或 $s=d$，有
$$
 \begin{aligned}
 \mathbb E_\sigma\left|F(h+s z)-F(x+s z)\right| &\le C H_J^*,
                                         \qquad F=Q,m[f],b[f],\\
 \mathbb E_{\sigma,\tau}\sum_{l\le J}\sum_P
  [q_P(h)^2+q_P(x)^2]\,
      |Q((h+s z)|_P)-Q((x+s z)|_P)|&\le C H_J^* .
 \end{aligned}                                                     \tag{2}
$$
这一步不能把 $h+s z$ 本身当成与 $\sigma$ 独立的原表。按原来的 $h$ 作固定次序替换 $h|_C\to x_C\rho_C$，$s z$ 从始至终放在共同背景内。核对新增费用如下。

* 在[逐胞比较 (4)–(7)](ancestor.md#一枚胞的一份账)及[重叠 (4)–(6)](overlap.md#新发生的接触费用)的证明中，局部上盖可全用 $h+2x$。确定的放大胞磁荷只变常数。近邻组允许包含 $s d_C x_C\rho_C$，即使这与被替换的分量**编号相同**。原场部分除当前胞以外不含此编号。对任一当前 $U=h|_C$ 或 $x_C\rho_C$，邻组的零背景接触损失由全部邻近编号的独算荷和减合并荷上盖。先合并原胞，所有摊开分量包括附加脉冲均以质量作为独算荷上盖，所得额外量至多为重叠 (5) 的积分，把 $v_*$ 换成 $2v_*$ 即可。故切面损失中仍只读 $h$。同时适用于 $P$ 内的部分截断。真实探针的其它费用同[探针 (6) 后](true-probe.md#单胞和整层)。
* [全部祖先 (8)–(10)](ancestor.md#对任意给定的胞求祖先权)使用下盖时，可以从实际外场中撤下附加脉冲再用原来的下盖。原始 $\sum_{l=j}^J A_l(C)^2$ 中各项不变，系数 $q_P(h)^2+q_P(x)^2$ 同样不变。被代价格切开的分量只需付 $2m(C)$，因为额外场在两边相同。对 $j<j_0$ 的有限粗层及负层也用同一论证。于是加权的第二行成立。

该论证与 09 端[自选半径 (5)](../../20261211-ising-c4-09/entropy/adaptive.md#同一外背景的单胞费用)相容。这里 $z$ 的总质量不要求有固定上盖，但每个编号的附加质量至多 $x_C$，并且使用自己的 $J$ 层半径。

## 探针和磁荷

记 $A^0=A+\Lambda$。由 09 端[非负子源方向的一致导数](../../20261211-ising-c4-09/polar/contact.md#非负子源方向的一致导数)，在 $x$ 处沿 $z\le x$ 有
$$
             H^0(x)[z]\le [A^0(x)-A^0(x+d z)]/d+C d.
$$
在 $h$ 处不要求 $z\le h$。对 $s\ge0$，$b,c$ 随源增加只减，且
$$
       \ell(h+s z;i)\le
                  \ell(h;i)+C_f s |z| b(h;i).
$$
沿用[单侧梯度 (1)](balance.md#梯度的单侧控制)的删根证明。将 $\Delta m_f$ 的增加只用全图磁化的增加上盖，由 GHS 及分离二点至多 $C_f s |z|$，路径权随场非增。故
$$
         [A^0(h)-A^0(h+d z)]/d\le H^0(h)[z]+C_f d |z|^2.
$$
用 (2) 首行取期望即给 (1) 的 $H^0$ 所需上盖。

## 粗层费用

对于固定的 $l,P$，$b(x|_P)[z|_P]\le Q(x|_P)$。因 $|p'_l(u)|\le C u$，将 $p_l(q_P(x))$ 换成 $p_l(q_P(h))$ 的绝对误差至多
$$
            C\big(q_P(h)^2+q_P(x)^2\big)\,|Q(h|_P)-Q(x|_P)|
$$
乘梯度后理解。用 (2) 第二行在 $s=0$ 求和。再对 $Q(x|_P)$ 沿 $z|_P$ 用割线，
$$
 \begin{aligned}
 b(x|_P)[z|_P]
    &\le [Q((x+d z)|_P)-Q(x|_P)]/d+C d Q(x|_P),\\
    [Q((h+d z)|_P)-Q(h|_P)]/d &\le b(h|_P)[z|_P] .
 \end{aligned}
$$
首行用 $z\le x$ 的正实部 Harnack 与 Cauchy 粗界，次行只用凹性。乘 $p_l(q_P(h))$ 后使用 (2) 比较割线。余项的系数满足
$$
         \mathbb E_{\sigma,\tau}\sum_{l\le J}\sum_P
                   p_l(q_P(h))Q(x|_P)\le C(1+T_J+H_J^*).
$$
把 $Q(x|_P)$ 换成 $Q(h|_P)$ 时用 (2)，剩余 $\sum_{0\le l\le J} E_l\le C T_J$ 由[切口稿末节](../../20261211-ising-c4-09/exchange/cut.md#直接后果)，负层用固定域容量与 $\sum_{l<0}g_l^2<\infty$。$x$ 自身的 $l>J$ 费用的导数在 $z$ 方向至多 $C E_J$，由 $z\le x$ 和[细层 (4)](local.md#部分摊开的共同费用)。相加，取 $d_C$ 为各胞上所测差为正时的指标，就得 (1)。

(1) 仅为一侧上盖，但可直接用于正的饱和比较。若 $T_J\le C(1+J)^p$，在 $N\le J\le2N$ 的选定层上 $H_J^*\le C N^{p-1}$，则取 $d=N^{-1/2}$ 时右边为 $O(N^{2p-1/2})$。所以 $p<1/8$ 时再乘 $T_J^2$ 仍趋于零。
