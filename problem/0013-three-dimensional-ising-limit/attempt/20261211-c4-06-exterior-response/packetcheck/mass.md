# 两个动量同时增大时的质量律

Lacia，ising-06。取伸缩不变概率及[梯度](gradient.md)、[原子方向](atom.md)、[移动分位数 (2)](quantile.md)所列候选输入。下文还用 07 的[分离谱窗 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/separation.md)（本机稿 Git blob `51aea831`），只取其中的角位置结论。两动量可比时可直接用本端[固定谱窗 (1)](../packet/continue.md)。由此将 07 的[迭代极限 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/commutator/iterated.md)传给两参数同时发散的序列，特别在普通范数中去掉质量下端的对数。本文未给全部切线或总质量无穷测度的同一结论。

## 结论

记
$$
   W_{p,r}(g)=r^2G(e^{ipx}g)Z_r,\qquad
   s_{p,r}=\frac{M}{|pr|},\qquad A=\frac{2j}{M},
                \qquad g\in C_c^\infty(\mathbb R^\times).
$$
$M>0$ 和 $j$ 为[角窗稿](../packet/band.md)的内部质量与整数自旋。令 $r=r_n\to+\infty$ 取 07 [多次样本 (4)](../../20261211-ising-c4-07-radial-comparison/wave/multiple.md#一个共同的正测度)的任一共同子列，$|p_n|\to\infty$，不限制相对速度。反号时用本端反号零点，同号另需 07 [同号张量条件](../../20261211-ising-c4-07-radial-comparison/chart/same.md)。沿用[梯度稿 (1)](gradient.md#记号)的 $\Pi,\omega$，令 $z=\eta(\{x\})$，$\mathfrak b=(x,z)_*\omega$。则对任一 $f\in C_b([0,\infty)\times\mathbb R)$，
$$
 \boxed{\quad
    \lim_n\langle W_{p_n,r_n}(g), f(s_{p_n,r_n},A)W_{p_n,r_n}(g)\rangle
          =\int_{z>0}|g(x)|^2 z\,f(z^{-1/2},x)\,d\mathfrak b(x,z).
       \quad}                                                       \tag{1}
$$
特别地 $\mathfrak b$ 在 $x$ 的边际是 $\beta_1=c\,dx/x^4$，$z\,d\mathfrak b$ 在 $x$ 的边际是 $d_2\,dx/x^6$，由 07 [标记 (1)–(3)](../../20261211-ising-c4-07-radial-comparison/commutator/mark.md)。负 $r$ 可按横反射处理，$p,A,x$ 同时换号，标记测度关于 $x$ 偶。

无需选子列即可得对于 $L\ge1$，
$$
 \boxed{\quad
    \limsup_{|p|,|r|\to\infty}
       \|\mathbf1_{M\le |pr|/L}W_{p,r}(g)\|^2
                    \le C_g e^{-c_g L} .\quad}                     \tag{2}
$$
常数可依赖所选不变概率。相同上盖乘二适用于带权 $1+s_{p,r}^2$ 的平方范数。这里只是两频同时发散后的上极限，未给允许 $L$ 随频率变化时的统一指数速度。

若两种符号都可用，$g$ 实，$p=p_n\to+\infty$，则对 $l\in C([0,\infty])$，
$$
 \boxed{\quad
   \lim_n\frac12\sum_{\epsilon=\pm1}
     \langle W_{\epsilon p,r}(g),
                   (1+s_{p,r}^2)l(s_{p,r})W_{\epsilon p,r}(g)\rangle
       =\int |g(x)|^2 (1+z)l(z^{-1/2})\,d\mathfrak b(x,z) .
       \quad}                                                       \tag{3}
$$
在 $z=0$ 处读 $z^{-1/2}=\infty$。这是两个调制符号的平均。式 (1) 中每个符号各自成立，已经确定全部有限质量比下的加权极限。

## 从大原子读到一枚小窗

先取 $f(s,A)=l(s)$，$l\in C([0,\infty])$。固定离零有界开区间 $I$，令 $\operatorname{supp}g\Subset I$，按[分位数 (1)](quantile.md#一枚可读原子)取 $\chi,h,\tau,\psi$，以 $b=1$ 定义 $B$。由该稿 (2)，有
$$
    \lim_n\langle e^{ip_n x_{*,n}}B_n Z_n,
                       l(s_{p_n,r_n}) e^{ip_n x_{*,n}}B_n Z_n\rangle
                  =\int |B(\eta)|^2 l(z_*^{-1/2})d\Pi(\eta),
                                                                    \tag{4}
$$
其中 $z_*=\eta(\{x_*\})$，在 $B=0$ 处填零。确实 (2) 在普通范数中传递乘子，随后把 $B$ 与乘上 $l$ 的同类振幅按该稿 (10) 用固定光滑柱函数逼近。对每份逼近由大窗平方加权弱收敛及矩上盖得到 (4)。一份样本至多一枚原子贡献，故右边也等于
$$
       \int_{z>0}|g(x)|^2 z\,l(z^{-1/2})
                      |\tau(a,H)\psi(z/a)|^2 d\omega(\eta,x) ,
       \qquad a=\eta(\chi),\quad H=\eta(h).
$$

取 $\tau=1$ 于 $a\ge2l_0,\ H\le L_0/2$ 的有效区间，以 $l_0,L_0$ 代替分位数稿中的 $l,L$，并使 $0\le\tau\le1$。因 $a\le H$，所要求的区间可用紧截断。小端、大端分别令 $l_0\downarrow0,L_0\to\infty$。在 $\Pi_n$ 的普通平方范数中，去掉 $\tau$ 的误差平方至多
$$
        C_g\left(2l_0\int a\,d\Pi_n+
                         \frac2{L_0}\int H^3\,d\Pi_n\right),
$$
由固定窗矩上盖一致趋零。对 $\Pi$ 同理。

只剩 $\psi$ 所删去的位置。若 $x\in\operatorname{supp}g$ 且 $1-\psi(z_x/a)\ne0$，则
$$
      \int_{y\ne x}\chi(y)\eta(dy)=a-z_x\ge a/5 .
$$
设 $m_0$ 为这些位置的 $\eta$ 质量，则 $m_0\le a$，故
$$
        m_0^2\le 5\iint_{I^2,\,x\ne y}\eta(dx)\eta(dy).             \tag{5}
$$
这对 $\eta_n$ 逐样本同样成立。左边乘 $\|g\|_\infty^2$ 控制遗漏位置对 $W$ 的普通误差平方，因相位模为一。右边也控制极限中被遗漏的对角质量，因这些位置的各原子质量平方和至多 $m_0^2$。在 $a=0$ 时上述各项都取零。此步无需移动相位的弱收敛，也未以近对角代替精确对角。

## 拼合小窗

先在支撑内部取有限个光滑小窗 $g_i=g\varphi_i$，$0\le\varphi_i\le1$，各支在闭包不交的离零开区间 $I_i$ 中，区间长度至多 $\delta$。所有区间位于共同紧集 $K\Subset E$。可将补窗 $g_0=g-\sum_i g_i$ 的代价作到任意小。具体在 $K$ 上作有限区间划分，在端点留窄隙，端点选在 $\beta_2|_{K^2}$ 两个投影和 $\beta_1$ 的非原子点处。窄隙总质量任意小，且
$$
    \|W_{p_n,r_n}(g_0)\|^2
       \le \int |g_0(x)g_0(y)|d\beta_{2,r_n}
          \longrightarrow \int |g_0(x)g_0(y)|d\beta_2
$$
的右端相应小。目标对角误差也由 $\beta_2$ 的投影控制。

对每个固定划分，在 $n\to\infty$ 时不同 $g_i$ 的 $W$ 配对在任一统一有界的联合谱乘子下趋零。确实由 07 [分离谱窗 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/separation.md#结论)，各自的 $A$ 谱可先限于不交开邻域。此处用普通范数即可。故只需对各小窗的二次读数求和。用 (4)–(5) 替换时，去掉 $\tau$ 后总误差的估算采用平方和。所有原始小窗普通平方范数之和至多
$$
      \|g\|_\infty^2\int_{K^2}d\beta_{2,r_n} ,
$$
一致有限。各窗的误差平方和至多
$$
      5\|g\|_\infty^2
              \beta_{2,r_n}\{x,y\in K:\ 0<|x-y|\le\delta\} .
$$
先取 $n$ 上极限，再令 $\delta\downarrow0$，按 07 [严格近点 (3)](../../20261211-ising-c4-07-radial-comparison/commutator/mark.md#同点与近点)得到零。由 Cauchy，带 $l$ 二次配对的误差和同样趋零。极限中删去的对角质量按 (5) 以 $\beta_2$ 的严格近点控制。至此得 (1) 的 $l$ 版本。

对 $A$ 再乘一枚固定连续有界函数，先取小窗，在稍大角邻域内用任一该窗的值作常数逼近。上述平方和上盖使总误差由共同紧段上的连续模控制。对 $s$ 的大端由[位置窗图上盖](../packet/band.md#图范数)有
$$
       \|W_{p,r}(g)\|+\|s_{p,r} W_{p,r}(g)\|\le C_g
                                    \qquad(|p|,|r|\ge2).
$$
该证明只用 $\|(e^{ipx}g)'\|_\infty\le C_g(1+|p|)$ 及单次位置上盖。目标端也有相同的有界二次矩。因此可截去 $s$ 无穷端，在紧矩形上用分离函数一致逼近，即得 (1)。

## 小质量与大质量

对任意趋于无穷的两列动量，先选定符号并提取多次取样共同子列。按 (1) 对闭区间 $s\le1/L$ 作上盖，得
$$
    \limsup_n\|\mathbf1_{s_{p_n,r_n}\le1/L}W_{p_n,r_n}(g)\|^2
        \le \int_{z\ge L^2}|g(x)|^2 z\,d\omega
        \le \|g\|_\infty^2
               \int_{\eta(K)\ge L^2}\eta(K)^2d\Pi .
$$
最后一步取 $K$ 覆盖 $g$ 的支撑。由[多次取样 (2)](../../20261211-ising-c4-07-radial-comparison/wave/multiple.md#同时取样)，$\int\eta(K)^j d\Pi\le C_K^j(j!)^2$，常数与子列无关，必要时先把 $K$ 稍作扩大。取 $j=\lfloor c_0 L\rfloor$，$c_0$ 固定充分小，用 $\eta(K)^2\le L^{4-2j}\eta(K)^j$ 于该尾段即可得 (2)，有界 $L$ 调整常数。按上极限选列证明无需预选子列的版本。

最后取实 $g$。由[调和式 (2)](../light/energy.md#调和能量的差)分别用于 $g\cos(px),g\sin(px)$，有
$$
   \frac12\sum_{\epsilon=\pm1}
        \big(\|s_{p,r} W_{\epsilon p,r}(g)\|^2
                      +p^{-2}\|W_{\epsilon p,r}(g)\|^2\big)
       = \int (g^2+p^{-2}g'^2)d\beta_{1,r}
          -\frac{r^2}{2p^2}\sum_{\epsilon=\pm1}
                   \|G((e^{i\epsilon px}g)')Z_r\|^2 .
$$
末项为 $O_g(r^{-2})$，由导数中两个剖面分别用同一大窗支配及两次取样上盖。故两符号的质量二次矩平均趋于 $\int |g|^2d\beta_1$。结合 (1) 的普通读数，对有限质量比窗已得 (3)。减去常数 $l(\infty)$ 后，以紧支连续窗一致逼近，余量用二次矩平均上盖，得到 (3) 全式。

**剩余。** $M/|pr|$ 趋于无穷时的能量平均由 $\mathfrak b$ 在 $z=0$ 的部分给出。此项可含极限样本的非原子位置和一次余量。本页未排除它，亦未从标记律推出原始零参数波的泄漏 $B$ 为零。
