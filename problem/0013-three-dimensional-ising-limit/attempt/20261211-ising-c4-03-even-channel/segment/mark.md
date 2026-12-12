# 角位置的逐频下界与临界障碍

本端 ising-03，Lacia。采用[二原子附近谱量 (1)](binary.md)，02 的[角读数 (1)–(3)](../../20261211-ising-c4-02-entropy/pencil/mark.md)和[角边缘的测度与归一](../../20261211-ising-c4-02-entropy/pencil/density.md)，以及 t13t 的[单切线式 (1)](../../20261211-conformal-locality/light/single.md)和[平衡平均 (3)–(5)](../../20261211-conformal-locality/escape/length/README.md#平衡平均)。版本在末节。上游均按同题候选输入使用。推导出的反证条件需要 02 [原格端点平衡 (1)–(2)](../../20261211-ising-c4-02-entropy/balance/return.md)的测度，允许总质量无穷。

## 结论

取 $\alpha=2\beta-1\in(0,1/2)$，这里 $\beta<3/4$ 为严格磁上幂。设 Comparator C 失败。在上述平衡测度的直积分中，按 02 角边缘稿归一，采用其角概率 $\mathbb P$。逐角点写 $\nu$ 为均值零、方差一的位置概率，$\mathcal A$ 是 02 角读数稿 (1) 含变分的 Hilbert 空间，期望只对角概率取。取任一符号 $\varepsilon=\pm1$ 及任一非零 $\chi\in C_c^\infty(\{y:\varepsilon y>0\})$。置
$$
 m_\xi(\nu)=\nu(\chi(y)e^{i\xi\log|y|}),\qquad
 L_\chi(\xi)[a]=\mathbb E[a\,m_\xi] .
$$
则存在 $c_\chi>0$，**所有充分大的 $|\xi|$** 均有
$$
  \boxed{\begin{aligned}
     \mathbb E|m_\xi|^4&\ge c_\chi |\xi|^{-2\alpha},\\
     \|L_\chi(\xi)\|_{\mathcal A^*}^2
                       &\ge c_\chi |\xi|^{-2-2\alpha}.
  \end{aligned}}                                                     \tag{1}
$$
第二式等价于对 $\mathcal A$ 的任一完整标准正交基 $(a_n)$ 作 $\sum_n |L_\chi(\xi)[a_n]|^2$ 的下界。这里及以下常数可逐行改小。

写 $r_a(y)dy=\mathbb E[a\nu(dy)]$。令
$$
         R_\chi(x)[a]=e^x\chi(\varepsilon e^x) r_a(\varepsilon e^x).
$$
此函数属于 $L^2(dx;\mathcal A^*)$，由 02 的 Hilbert–Schmidt 上盖。于是所有充分小的 $|t|>0$ 有
$$
 \boxed{\quad
    \int\|R_\chi(x+t)-R_\chi(x)\|_{\mathcal A^*}^2dx
                       \ \ge\ c_\chi |t|^{1+2\alpha}.
    \quad}                                                           \tag{2}
$$
因此若在 C 失败时给出的任一上述平衡测度上，能在任一侧的任意一个离零开段内，对一枚非零窗沿一列证明 (1) 或 (2) 中一项为相应的小量，就排除 C 失败。对 02 角读数稿 (3) 中任一 $k=1,2$ 的联合平方模，同样只需在一枚有界开对数区间内沿列达到 $o(|t|^{1+2\alpha})$。已有的是 $O(|t|\log^2(2/|t|))$，尚不足够。末节给出只用其 (1)–(3) 时的障碍。

## 从切线到角谱

采用 02 角边缘稿的 $\pi_*$。由 t13t 的平衡平均，若 C 失败，则
$$
                \pi_*\{X:P_X(1,1/2)>0\}>0.
$$
确实若 $P_X(1,1/2)\le0$ 几乎处处，正部可积且为零，违反该稿 (4)。这里已使用其关于全体固定点时排慢漂移的前件。改动平衡测度的整体正常数不影响结论。对这份正测度集中的每枚切线，$\Lambda_{X,a}(r,l)$ 在 $0<l<r$ 是不恒零的实解析密度。若恒零，则 $P_X$ 关于第二变量仿射，由两端取零即为零。特别地，在任一非空开子区中都有密度非零的点。

先看 $\varepsilon=1$。任取一段紧含于 $\{\chi\ne0\}$ 的正开区间，考察满足
$$
                   \sqrt{(r-l)/l}
$$
落入该区间的构形。这是非空开子区。在其中的一枚非零点附近可按[有号配对稿](contact.md#公式)取 $I,J,f,\eta$ 使 $\mathscr D_f(\eta)\ne0$，且二原子族 $C_f$ 的全部 $(a,b)$ 均满足 $\sqrt{b/(-a)}$ 紧含于该区间。只需把 $r$ 的区间和 $l$ 的区间缩到该点附近，密度在所用矩形内保持同号。负侧用 $-\sqrt{l/(r-l)}$ 同理。这里 $a$ 作为中心坐标时与磁接触下标无关。

取该枚切线，由[二原子稿 (1)](binary.md#结论)存在一枚正长度紧带，使 $Z_X$ 在此带与 $E_{C_f}\le t^2$ 的交集上有平方谱量至少 $c_X t^{2\alpha}$，对所有充分小的 $t$。在逐点概率 $p$ 上，记 $\lambda=\sqrt{p(x^2)}$，$\nu$ 为 $x/\lambda$ 的分布。若 $E_{C_f}(p)\le t^2$，将原变量移到最近中心 $a,b$，得到一对随机变量 $X_0,X_1$，其中 $X_0$ 服从 $p$，$\|X_0-X_1\|_2\le t$。由均值零及两中心离零有正距，
$$
       \Pr(X_1=b)=\frac{-a}{b-a}+O(t),\qquad
                     \lambda=\sqrt{-ab}+O(t).
$$
常数在所选中心紧族上一致。于是对正侧测试，
$$
    m_\xi(\nu)=\frac{-a}{b-a}\,
           \chi\!\left(\sqrt{b/(-a)}\right)
             e^{i\xi\log\sqrt{b/(-a)}}+O\big((1+|\xi|)t\big) .
$$
理由是原测试补零后全局 Lipschitz 常数为 $O_\chi(1+|\xi|)$。负侧换成另一权和另一位置。主项模有正下界。取 $t=c_X'/(1+|\xi|)$，常数充分小，就在上述交集上得到 $|m_\xi|\gtrsim_X1$。

在各切线引入同一个正径向权 $w(\lambda)=\lambda^2/(1+\lambda^2)$，它在每个正长度紧带有正下界。故上述每枚切线有
$$
  \liminf_{|\xi|\to\infty} |\xi|^{2\alpha}
          \int w(\lambda)|m_\xi(\nu)|^4\,d\|Z_X\|^2>0 .              \tag{3}
$$
这里 $d\|Z_X\|^2$ 表位置概率的共同谱读数，限于正长度。选择中心和常数都只用于逐点证明 (3)，不用作可测选择。积分对象由可数紧长度带及共同谱演算得到。对 (3) 左边沿任意趋于无穷的频率列用 Fatou，再用 $Z=\sigma d/\lambda$ 的伸缩分解，即
$$
 \int d\pi_*(X)\int w(\lambda)|m_\xi(\nu)|^4\,d\|Z_X\|^2
     = c_*\left(\int_0^\infty\frac{d\lambda}{1+\lambda^2}\right)
                                      \mathbb E|m_\xi|^4 ,
$$
其中 $0<c_*<\infty$ 由应力归一决定。该分解对共同位置读数成立，原位置为 $\lambda y$。若 (1) 第一式失败，选取使重标后的左端趋零的列即与 (3) 矛盾。

## 带变分的检验

在 $\mathcal A$ 中取
$$
                  a=\overline{m_\xi}\,|m_\xi|^2 .
$$
这是实虚两个剖面的复多项式。用 $V_0$ 表 02 角读数稿 (1) 的未归心变分，则
$$
            \|V_0\|_\infty+\|V_0'\|_\infty
                      \le C_\chi (1+|\xi|)|m_\xi|^2 .
$$
归心需减去一次和二次多项式及常数。各系数由同一上盖控制，因 $\nu(1)=\nu(y^2)=1$。所以
$$
     \nu(|V'|^2)+\nu\!\left(\frac{|V|^2}{1+y^2}\right)
           \le C_\chi(1+\xi^2)|m_\xi|^4 .
$$
没有去掉改变原子权重的变分项。又 $|m_\xi|\le\|\chi\|_\infty$，因而
$$
       \mathbb E|m_\xi|^4=L_\chi(\xi)[a]
        \le C_\chi(1+|\xi|)\|L_\chi(\xi)\|_{\mathcal A^*}
                                    (\mathbb E|m_\xi|^4)^{1/2}.
$$
这证明 (1) 第二式。三次多项式使变分费用本身带四阶矩，若只用一次测试会多损失一份幂次。

$L_\chi(\xi)$ 是 $R_\chi(x)$ 关于 $x$ 的正号 Fourier 变换。对 (1) 第二式在 $|t|^{-1}<\xi<2|t|^{-1}$ 积分，乘 $|e^{it\xi}-1|^2$，由 Plancherel 得 (2)。若改用 02 的 $k$ 权，乘回固定光滑因子 $e^{(1/2-k)x}\chi(\varepsilon e^x)$，其自身平移所致误差对平方模为 $O(t^2)$，由 $1+2\alpha<2$ 可吸收。可在任一预定开区间内取支撑与边界留正距的 $\chi$。

## 纯二原子的检验

以下仅为抽象概率律，检验 02 角读数稿的 (1)–(3)，不主张实现该稿的物理输入。取
$$
    0<w<1,\qquad u=1-w,\qquad
    d\mathbb P=\frac{dw}{\pi\sqrt{wu}},\qquad
    \nu_w=w\delta_{\sqrt{u/w}}+u\delta_{-\sqrt{w/u}} .
$$
这与 06 的[归心倾斜 (1)](../../20261211-c4-06-exterior-response/invariant/binary.md)所列两位置例在除去真长度并归一后相同。每个点均为两原子。设 $x=\tfrac12\log(u/w)$，则 $h(x)dx=d\mathbb P$，$h(x)=1/(\pi\cosh x)$，$A(x)=a(w(x))$。

对每个读数多项式，归心变分满足 $\nu(V)=\nu(V')=\nu(yV')=0$。故在两原子上 $V'$ 都为零。沿 $w$ 作一次变分时，因概率总量、均值和二阶矩均固定，可以把 $V_0$ 换成 $V$，所以 $a'(w)=V(\sqrt{u/w})-V(-\sqrt{w/u})$。即两处取值分别为 $u a'(w)$ 和 $-w a'(w)$。因此
$$
  \nu(|V|^2/(1+y^2))=2w^2u^2|a'(w)|^2,\qquad
  \|a\|_{\mathcal A}^2
       =\int h(x)(|A(x)|^2+\tfrac12|A'(x)|^2)\,dx .
$$
由于 $(\log h)'$ 有界，$a\mapsto H=\sqrt h\,A$ 给至 $H^1(\mathbb R)$ 的等价范数同构。满射性在闭包上成立，因为任意紧支光滑 $A$ 都是正侧单一剖面 $g(y)=(1+y^2)A(\log y)$ 的读数，负侧补零。

对 $y>0$，直接换元得
$$
          r_a(\pm y)=\frac{2}{\pi(1+y^2)^2}A(\pm\log y).
$$
于是 02 角读数稿 (2)–(3) 的两个对数输出，除反射外都是 $H\mapsto p_k H$，其中
$$
          p_k(x)=\frac{2e^{(k+1/2)x}}{\pi(1+e^{2x})^2\sqrt{h(x)}},
                         \qquad k=1,2 .
$$
$p_k,p_k'$ 均平方可积。相对于通常 $H^1$ 范数，此算子的 Hilbert–Schmidt 核在输入 Fourier 坐标为 $p_k(x)e^{ix\xi}/\sqrt{2\pi(1+\xi^2)}$，故平方可积。平移差算子的 Hilbert–Schmidt 范数平方为
$$
     \iint\frac{|p_k(x+t)e^{it\xi}-p_k(x)|^2}{2\pi(1+\xi^2)}
                                                     \,d\xi\,dx
                            \asymp |t|\qquad(t\to0).
$$
确实只改 $p_k$ 的贡献为 $O(t^2)$，不改 $p_k$ 而改相位的贡献由 $|\xi|\sim1/|t|$ 给下界，分两段积分给同阶上界。等价输入范数保持两侧比较。换任意一枚非零紧窗仍有相同阶。由此即使把 02 的联合平方模上盖中的对数因子全去掉，这些估计本身也未必给二原子邻域的衰减。

**版本与界限**　按本机文件最后提交，02 角读数与角边缘为 6047a635，端点回归为 d1fd14a0，t13t 单切线式为 bb97a01b，平衡平均为 a14442a3，本端二原子稿为 f269ae46。06 的归心倾斜例取 2026-12-12 06:20 UTC 本机第一版，仅用于指明已有例的来源。另补记本端[小长度稿 (3)](edge.md)及[配对稿](contact.md#固定频率上的读取)中的二阶矩与位置支撑结论，同 06 的[位置稿 (1)](../../20261211-c4-06-exterior-response/recovery/position.md)本机 f2c7d220 独立重合。本文未证明 (1) 或 (2) 所需的趋零，不把概率律例当作 Ising 切线。
