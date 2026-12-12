# 标记谱的计数分离和典型阶数

接[两剂量表 (1)–(4)](pulse.md)。在那里的原格上定义概率变量 $T_h$ 和条件 Poisson 变量 $N_h$，
$$
     b(\sqrt s\,h)=E e^{-sT_h},\qquad
     N_h\mid T_h\sim\mathrm{Pois}(T_h).
$$
前一式由[磁梯度谱 (1)–(3)](ordered.md)。$h$ 是有限非负站表，标记在原点。沿用该稿的 $R_j,M_j$，定义时质量取站权总和，$Q$ 用未归一的真实磁荷。则
$$
     D_0 R_j(h)=\Pr(N_h\ge j),\qquad
     D_0 M_j(h)=E T_h^j/j!\qquad(j\ge1).                           \tag{1}
$$
这里 $D_0$ 表在原点加入一份实源的一阶右导数。这两个量只须有限次读磁荷的导数。$R_j$ 是把平方倒根 $\lambda$ 换成 $\lambda/(1+\lambda)$ 后的 $j$ 阶磁荷谱矩，故第一项在任意原格表上介于零和一之间。

## 典型阶数

用两剂量稿的 $\tilde h_n,h_n,d,m,r_X$。定义
$$
    H_n=r_Xn\epsilon_n^2,\qquad L_n=n\epsilon_n^{2m},\qquad
    c_n=E T_{h_n},\quad \tilde c_n=E T_{\tilde h_n}.
$$
可令 $\epsilon_n$ 衰减充分慢，使 $L_n/\sqrt{H_n}\to\infty$，例如 $\epsilon_n=n^{-1/(8m)}$。有
$$
   c_n,\tilde c_n\sim H_n,\quad c_n-\tilde c_n\sim d L_n,\quad
   \operatorname{Var}T_{h_n}+\operatorname{Var}T_{\tilde h_n}
                                      =O(n\epsilon_n^4).
$$
确实这些式子是[两剂量稿的复对数近似](pulse.md#任意次复用)在 $s=t^2=0$ 求一阶与二阶导数的结果。$E N=E T,\ \operatorname{Var}N=E T+\operatorname{Var}T$。因此在 $j_n$ 取两均值中点的最近整数时，
$$
 \boxed{\qquad
       D_0 R_{j_n}(h_n)-D_0 R_{j_n}(\tilde h_n)\to\operatorname{sgn}d .
       \qquad}                                                      \tag{2}
$$
仅用切比雪夫界即可。即使全表的 $F$ 任意小、$b(h_n)=b(\tilde h_n)$，这两组带标记的概率仍可被一条阈值分至两端。相反，对任意**固定** $p>0$，
$$
       D_0 M_p(h_n)/D_0 M_p(\tilde h_n)\to1,\qquad
               D_0 R_p(h_n),D_0 R_p(\tilde h_n)\to1 .
$$
因为两份 $T/H_n$ 都依概率趋一，且在零点附近的矩母函数一致有界，由同一解析近似可知。非整数的 $R_p$ 用[不完全 Gamma 核 (3)](ordered.md)。

甚至相应计数概率的亲和度 $\sum_j\sqrt{\Pr(N_{h_n}=j)\Pr(N_{\tilde h_n}=j)}$ 趋零，只须按 (2) 分成两段用 Cauchy。此结论没有对未标记的磁荷谱作同一断言。

## 大阶系数的精确指数

仅要求 $L_n\to\infty$。取任意固定 $\theta>0$ 及正整数 $j_n/H_n\to\theta$。则
$$
 \boxed{\begin{aligned}
  \frac1{L_n}\log\frac{\Pr(N_{h_n}=j_n)}{\Pr(N_{\tilde h_n}=j_n)}
          &\longrightarrow d\big((1-\theta)^m-(1-\theta)\big),\\
  \frac1{L_n}\log\frac{D_0 M_{j_n}(h_n)}{D_0 M_{j_n}(\tilde h_n)}
          &\longrightarrow d\big((-\theta)^m+\theta\big).
 \end{aligned}}                                                     \tag{3}
$$
因此相同的一次配平可同时读出各固定正比例阶数的差，不需要先判断真实 $m$ 是否为二。若只选 $\theta=1/2,3/2$，首行两个极限一定非零且异号。若只选 $\theta=1/2$，末行一定非零，符号为 $d$ 的符号。

同时证明两式。取 $a=1,0$，分别为第一、第二行所用。要比较的系数分别是 $[z^{j_n}]e^{P_n(z)}$ 及其带波浪号版本，其中
$$
          P_n(z)=\log b(\sqrt{a-z}\,h_n).
$$
这里按偶函数取解析版本。对任意固定复紧集，最终有此解析对数，且
$$
 \begin{aligned}
         P_n(z)&=H_n(z-a)+O(n\epsilon_n^4)+o(1),\\
         \tilde P_n(z)&=H_n(z-a)+O(n\epsilon_n^4)+o(1),\\
         P_n(z)-\tilde P_n(z)&=L_n d\big((a-z)^m-(a-z)\big)+o(L_n).
 \end{aligned}                                                       \tag{4}
$$
这些式子连同任意固定阶导数均成立，由两剂量稿及 Cauchy 公式即可。

为简记将 $j_n$ 写作 $j$。在 $\theta$ 附近取唯一解 $x$ 使 $x P_n'(x)=j$，则 $x\to\theta$。同样得到 $\tilde x$，并有 $|x-\tilde x|=O(L_n/H_n)$。记 $V=xP_n'(x)+x^2P_n''(x)\sim j$。圆周取系数给
$$
        [z^j]e^{P_n(z)}
          =\frac{\exp(P_n(x)-j\log x)}{\sqrt{2\pi V}}(1+o(1)).      \tag{5}
$$
确实在 $-\pi\le u\le\pi$，主项 $H_n x(\cos u-1)$ 至多 $-c_\theta H_n u^2$。余项的实部相对于 $u=0$ 的改变量为 $o(H_n)u^2$，因为一阶导数实部为零，二阶导数用 (4)。而 $P_n(xe^{iu})-P_n(x)-iju=-V u^2/2+O(H_n |u|^3)$。把 $u$ 乘 $\sqrt V$ 后支配收敛即得 (5)。

两式 (5) 作比取对数。行列式因子之差为 $o(1)$。把第二个指数的 $\tilde x$ 换成 $x$，由驻点处一次项消失，只付 $O(L_n^2/H_n)=o(L_n)$。由 (4) 末行取 $x\to\theta$ 即得 (3)。

## 解释范围

$N_h$ 是由磁梯度谱定义的附加整数随机变量，[分块稿][block]中按大小排列的零点排名不等于这里的 $j$。本页用了 (1) 的概率表示及复解析估计，不涉及高排名零点自身的位置比较。由 C 失败选择模板所需的上游假设同[两剂量稿](pulse.md)。

[block]: ../../20261211-c4-01-dilation-order/rank/block.md
