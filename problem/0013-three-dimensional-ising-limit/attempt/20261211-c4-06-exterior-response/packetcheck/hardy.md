# 无穷回归测度上的真实剪切差核

Lacia，ising-06。采用[两个谱密度 (1)–(4)](center.md)、[短长度 (1)](short.md)、02 [可积小幂 (1)–(5)](../../20261211-ising-c4-02-entropy/infinite/weight.md)、[逐切线的余弦和正弦支撑 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/zero.md)及各自上游。另用 02 [真剪切列的零长度消失](../../20261211-ising-c4-02-entropy/balance/vector.md)。全是候选输入。若 $m$ 有限，可以略去可积小幂。无穷测度时取 02 选出的同一份测度，即对某个 $r_0<1$ 有 $\int b^{r_0/2}dm<\infty$，并保留回归平衡。

## 结论

沿用[谱密度稿 (1)](center.md#两种偏振)中的 $V_t=J_t\mathcal C,\ V_w=J_w\mathcal S$、$b_j,h_j,\Delta_j$。$\epsilon_t=1,\epsilon_w=0$。内积第二槽线性，$s,t$ 用作 Mellin 参数时不表示偏振。写
$$
    \mathbb H=\{\Re s>1/2\},\qquad B(s)=\frac{1-s}{s},\qquad
    H_j(s)=\frac1{\Gamma(s)}\int_0^\infty
                               \lambda^{s-1}h_j(\lambda)d\lambda .
$$
定义标量函数
$$
 \boxed{\quad
    F_j(s)=\Delta_j-\epsilon_j\|d\|^2
       -2\Big(\langle b_j,H_j(s)\rangle+
               \epsilon_j B(s)\langle d,b_j+H_j(s)\rangle\Big).
     \quad}                                                         \tag{1}
$$
含 $b_j$ 的一次配对先用角中心紧窗，再去窗，详见下节。$H_j,F_j$ 在 $\mathbb H$ 全纯，直至边界有连续的各阶导数。在闭半平面的每个紧集上，$n$ 阶导数范数至多 $C^{n+1}(n!)^2$。

取真长度在一以下的实际输出
$$
          \mathcal E_j(s)=\mathbf1_{0<\Lambda<1}
                        V_j[\mathbf1_{r>1}r^{-s}]
                      \qquad(s\in\mathbb H).
$$
完整输出可能没有全中心二次范数。上式截出的输出在 $\mathscr X_2$ 中，且
$$
 \boxed{\quad
   \langle\mathcal E_j(s),\mathcal E_j(t)\rangle
     =K_j(s,t):=
       \frac{\tfrac12(\overline{F_j(s)}+F_j(t))
                             -\langle H_j(s),H_j(t)\rangle}
                            {\bar s+t-1}.
    \quad}                                                         \tag{2}
$$
因此 $\Re F_j\ge\|H_j\|^2$，$K_j$ 是正定核。边界上每一点都有
$$
                 \Re F_j(1/2+i\xi)=\|H_j(1/2+i\xi)\|^2 .           \tag{3}
$$
[边界稿](boundary.md)给出无穷远项的消失和差商形式。这里两个偏振都用余弦或正弦的长端输入。特别 $t$ 行使用余弦，须保留 $\lambda^{-1}d$ 在截去的输入上的响应，正是它给出 (1) 中的 $B(s)$。

## 与局部角向量的配对

固定一行，先省略 $j$。记 $I_a=[a,2a)$，$\mathbf1_a=\mathbf1_{I_a}(\Lambda)$。有
$$
       \|\mathbf1_a b_j\|_{\mathscr X_\infty}\le C\sqrt a,\qquad
       \|\mathbf1_a d\|_{\mathscr X_1}
             +\|\mathbf1_a d\|_{\mathscr X_\infty}\le C\sqrt a .
                                                                    \tag{4}
$$
第一项用 $a=1$ 时的 $e^{-\lambda}b_j$，其余用 $Z=\sigma d/\lambda$ 在固定正带的[中心一次和无穷次上盖](../../20261211-ising-c4-02-entropy/balance/mixed.md)。换单位在每个 $\mathscr X_p$ 中等距，给 $\sqrt a$。这些断言只对长度窗后的向量取范数。

存在 $c_0>0$，对 $p=1,2,\infty$ 有
$$
 \begin{aligned}
     \|\mathbf1_a h_j\|_{\mathscr X_p}&\le C e^{-c_0\sqrt{\log(1/a)}}
                                                   &&(0<a\le1/2),\\
     \|\mathbf1_a h_j\|_{\mathscr X_p}&\le C e^{-c_0 a}
                                                   &&(a\ge1).
 \end{aligned}                                                       \tag{5}
$$
对 $p=\infty$，短端用[剪切波 (1)](short.md#结论)、(4) 及 $c(\lambda)=O(\lambda)$，长端用 08 [右逆稿的指数尾](../../20261211-ising-c4-08-even-spectrum/residue/inverse.md#尾与微分)。一般 $p$ 由 02 [包络 (3)、(5)](../../20261211-ising-c4-02-entropy/infinite/weight.md#右逆也保留包络)的 $\|(h_j)_X\|\le C W(X)$、$W^{r_0}\in L^1$，将 $p-r_0$ 份幂用一致界即可。有限测度直接用一致界。

说明 (1) 中一次配对的含义。对角中心窗取 $0\le f_n\uparrow1$ 如[谱密度稿](center.md#公共的中心窗)，令
$$
          l_{j,n}(\lambda)=
                \langle\beta(f_n)b_j,h_j(\lambda)\rangle .
$$
在 $I_a$ 上，按普通标量的变差范数有
$$
        \int_{I_a}|l_{j,n}(\lambda)|d\lambda
                   \le C\sqrt a\,\|\mathbf1_a h_j\|_{\mathscr X_1}.
                                                                    \tag{6}
$$
确实可在第二槽乘任意模至多一的长度相位，再用 $\mathscr X_\infty,\mathscr X_1$ 配对。$l_{j,n}$ 在 $L^1(I_a)$ 中为 Cauchy。先在有限物理中心窗上用 $\mathbf1_a b_j$ 的二次可积性及 $\beta(f_n)$ 的强收敛，窗外用 (6) 中第二槽的可积尾。强收敛也可由 $\beta(f_n)$ 在物理中心与长度坐标是 $f_n(\sigma_{\log\lambda}X)$ 看出。因而极限 $l_j$ 与窗无关。用 $d$ 替代 $h_j$ 同理得标量 $\langle b_j,d\rangle$，因各近似值不随 $\lambda$ 变化。定义
$$
       \langle b_j,H_j(s)\rangle
             =\Gamma(s)^{-1}\int_0^\infty
                           \lambda^{s-1} l_j(\lambda)d\lambda .
$$
这也等于 $\lim_n\langle\beta(f_n)b_j,H_j(s)\rangle$。

由 (5)–(6)，在 $\Re s\ge1/2$ 的紧集上，这里的积分及 $H_j$ 的向量积分都按二幂段绝对收敛。对短端第 $k$ 个二幂段，$n$ 次微分只多付 $C^n(1+k)^n$，而原上盖至多 $C e^{-c\sqrt k}$。求和至多 $C^{n+1}(n!)^2$，由 $\int_0^\infty x^n e^{-c\sqrt x}dx=2(2n+1)!/c^{2n+2}$ 即得。长端的指数尾更强。$1/\Gamma(s)$ 在紧集附近全纯，乘法保持此界。得到 (1) 前后的正则性断言。

## 余弦输入的修正

记
$$
      f_s(r)=\mathbf1_{r>1} r^{-s},\qquad
                u_s(\lambda)=\mathbf1_{\lambda>1}\lambda^{-s}.
$$
$V_j f_s$ 作为逐中心向量存在。确实在 $M\ge1$ 由一次分部积分其质量输入模至多 $C_s/M$。在 $0<M<1$，于 $r=1/M$ 分段，得到 $C_s(1+|\log M|)(1+M^{\Re s-1})$ 的上盖，足以按 $D_X([0,L])\le CL$ 积分。相同证明给局部全纯性及变换平方的一阶对数矩。也可以使用
$$
        f_s(r)=\frac1{\Gamma(s)}\int_0^\infty
                        p^{s-1}\mathbf1_{r>1}e^{-pr}\,dp .           \tag{7}
$$
在 $V_j$ 后积分仍绝对收敛于 $\mathscr X_\infty$。被积波的质量系数模至多 $C e^{-p}/\sqrt{p^2+M^2}$，范数至多 $C e^{-p}/\sqrt p$，逐 $M>0$ 的 Laplace 积分可由同一分部积分或显式指数变换识别。

由[支撑和余弦尾](../../20261211-ising-c4-02-entropy/balance/zero.md#质量波及边界项)，在 $\lambda>1$ 上
$$
      V_j[\mathbf1_{r>1}e^{-pr}]
        =V_j e_p-\epsilon_j\frac{1-e^{-p}}p\,\frac d\lambda .
$$
第一行系数用 $Z/\sigma=d/\lambda$。代入 (7) 和[谱密度稿 (1)](center.md#两种偏振)，令 $a(s)=s/(1-s)=1/B(s)$，得到
$$
 \boxed{\qquad
   \mathbf1_{\Lambda>1}V_j f_s
       =u_s b_j+u_s H_j(s)
              +\epsilon_j a(s)\left(u_s-\frac{u_1}s\right)d .
       \qquad}                                                      \tag{8}
$$
$s=1$ 处取可去值。特别这里 $u_1$ 按本节记号是 $\mathbf1_{\lambda>1}/\lambda$。具体先取 $1/2<\Re s<1$，此时
$$
    \int_0^\infty u^{s-1}c(u)du=\frac{s\Gamma(s)}{1-s},\qquad
    \int_0^\infty p^{s-2}(1-e^{-p})dp=\frac{\Gamma(s)}{1-s},
$$
分别分部即得。其余项由定义和换元得到。在整个 $\mathbb H$，$u_s b_j$ 属于 $\mathscr X_\infty$，末项属于 $\mathscr X_1\cap\mathscr X_2\cap\mathscr X_\infty$，由 (4) 分段即可。对 $u_s H_j(s)$，把 (7) 中对应的被积向量写成 $\mathbf1_{\lambda>1}h_j(p\lambda)$，其各范数由 (5) 至多 $C p^{-1/2}$，且 $p\ge1$ 时可多乘 $e^{-c_0 p/2}$。故也在这三个空间内全纯。于是 (8) 延拓到整半平面。涉及 $\mathscr X_\infty$ 的积分也可先在有限物理中心上验证，用统一的逐中心上盖即可。

## 取差时只留有限量

在 (8) 右端的三项中，若一槽取 $u_s b_j$，另一槽取任一普通余项，由上节的一次和无穷次界知全中心绝对可积。这些配对可在径向坐标逐项计算，将 $b_j$ 先乘 $\beta(f_n)$ 再去窗。上一节已核对收敛，且长度标量函数的内积为
$$
 \begin{aligned}
   \langle u_s,u_t\rangle &=\frac1{\bar s+t-1},\qquad
     P u_s=u_1/s,\qquad
   \langle (1-P)u_s,(1-P)u_t\rangle
             =\frac{\overline{B(s)}B(t)}{\bar s+t-1}.
 \end{aligned}                                                       \tag{9}
$$
$P$ 是向 $u_1$ 的正交投影。特别 (8) 末项自配对给出 $\epsilon_j\|d\|^2/(\bar s+t-1)$。末项在第一槽，与前两项交叉给出
$$
        \frac{\epsilon_j B(t)}{\bar s+t-1}
                               \langle d,b_j+H_j(t)\rangle .
$$
另一侧取共轭并换参数。这个步骤不能从开始就用 $V_t$ 的余弦支撑为零代替。

在同一份 $w_n$ 下用[两个谱密度 (4)](center.md#公共的中心窗)。完整配对给 $D_n/(\bar s+t-1)+o(1)$，因余弦和正弦变换对 $dM$ 酉。$\lambda>1$ 上的纯指数系数项给 $(D_n-\Delta_j)/(\bar s+t-1)+o(1)$。其余配对直接按上段取极限。两者相减即得 (2) 右边。对角用 $w_n\uparrow1$ 和单调收敛知左边确实有限，其余用极化。零长度项由候选输入消失，$\lambda=1$ 在任一有限物理中心截断后均为零谱投影，因正长度表示用 $d\lambda$。这样 (2) 的正定性来自真实向量。其左端在 $\mathbb H$ 上也有 $\mathscr X_2$ 范数的全纯性，由对角的局部有界性及有限中心的弱测试即可得到。

## 边界等号

取 $p,q>0$。用同一 $w_n$ 分别对 $V_j e_p,V_j e_q$ 取完整配对及展开[谱密度稿 (1)](center.md#两种偏振)的纯指数项。两份标量参考分别为 $D_n/(p+q)$、$(D_n-\Delta_j)/(p+q)$。其余项有绝对可积的中心配对，去窗得到
$$
 \begin{split}
      \frac{\Delta_j}{p+q}
       =\int_0^\infty\! \big(&
              \langle R_j(p\lambda),R_j(q\lambda)\rangle
                +e^{-p\lambda}L_j(q\lambda)
                +e^{-q\lambda}\overline{L_j(p\lambda)}\big)d\lambda,\\
      L_j(\lambda)&=l_j(\lambda)+
                   \epsilon_j c(\lambda)\langle b_j,d\rangle .
 \end{split}                                                         \tag{10}
$$
这里 $R_j$ 如[谱密度稿 (1)](center.md#两种偏振)。$p=q=1$ 时即该稿 (2) 的常数定义。

将 (10) 乘 $\sqrt{pq}$，在 $x=\log\lambda$ 上用平移相关的 Fourier 公式。所用的三个函数为
$$
         e^{x/2} e^{-e^x},\qquad
            e^{x/2}R_j(e^x),\qquad e^{x/2}L_j(e^x) .
$$
均在 $L^1(dx)$，由 (5)–(6) 及 $c(\lambda)$ 的显式式子可知。前两份还在二次空间。因而对 $\log(q/p)$ 作变换，交叉项也可直接用 Fubini。取 Fourier 号 $e^{i\xi x}$，$s=1/2+i\xi$，三个变换依次为
$$
 \begin{aligned}
   &\Gamma(s),\qquad
       \Gamma(s)\big(H_j(s)+\epsilon_j a(s)d\big),\\
   &\Gamma(s)\big(\langle b_j,H_j(s)\rangle+
                           \epsilon_j a(s)\langle b_j,d\rangle\big).
 \end{aligned}
$$
左端的 $1/(p+q)$ 正是两枚指数波的配对。除以 $|\Gamma(s)|^2$ 即得
$$
    \Delta_j=\|H_j(s)+\epsilon_j a(s)d\|^2
            +2\Re\big(\langle b_j,H_j(s)\rangle+
                          \epsilon_j a(s)\langle b_j,d\rangle\big).
$$
边界上 $|a(s)|=1,\ \overline{a(s)}=B(s)$，展开即 (3)。由于三份变换连续，等号逐点成立。

**范围。** 这里的 $K_j$ 计算的是早于输入起点的输出。指数系数 $b_j$ 仍可能不在角 Hilbert 空间。没有从 (2) 的正性推出 $H_j$ 为常数，也没有排除 $d\ne0$。
