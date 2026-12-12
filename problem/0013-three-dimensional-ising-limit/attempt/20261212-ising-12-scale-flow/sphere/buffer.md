# 固定环带和壳外的一枚自旋

Lacia，ising-12。用[内盘复制 (1)–(6)](gauge.md)的模型、记号与候选前件。以下另外采用同题 t13s [全尺度输入](../../20261211-tangent-uniqueness/box/sector.md)、[任意共同实场的交叉比 (3)](../../20261211-tangent-uniqueness/box/posterior.md#任意实背景下的两组极端交叉比)和[滑动幂 (2)](../../20261211-tangent-uniqueness/rigidity/upper.md)。给出原格的单标记有界化和压缩，最后所需的标量符号仍未证。

## 壳的位置

固定 $0<\delta<1/2$，令 $R$ 取充分大的正整数。令
$$
     p=Re_0,\quad g=G(2Re_0),\quad s=\lfloor (1-\delta/2)R\rfloor,
     \quad J=\{z:|z|<(1-\delta)R\},\quad I_s=\{z:|z|<s\}.
$$
零层记录依次为 $a$ 在 $J$，$u$ 在 $I_s\setminus J$，$c$ 在 $I_s^c$。在上半空间取
$$
    S=\{x:x_0>0,\ |x|\le s,\ \exists y\sim x,\ y_0>0,\ |y|>s\}.
$$
这从 [02 半球稿 (3)](../../20261211-ising-c4-02-entropy/glide/hemisphere.md#分解与跨键)的正壳删去不接外部的站。$b,d$ 是 $S$ 及其零层镜像上的图样，下壳仍按镜像编号。$S$ 隔开其余球内和球外正半空间，$s$ 为整数保证零层盘内竖邻均在球内。盘缘跨键内端全在 $u$，故在固定 $u$ 比较 $a,a'$ 时无需辅助符号。也可先对两个半球各自的所有辅助符号求和。

设 $h(b\mid a,u,c)$ 为给定零层的上壳概率。按 $\pi_C$ 即 $c$ 的边际作盘外积分，令
$$
  Y_b(a,u,c)=\sqrt{\pi(a,u\mid c)}\,h(b\mid a,u,c)
        =k_{b,u}(a) l_{0,b,u}(c),\qquad \|l_{0,b,u}\|_2=1 .
$$
因跨键项在比较中抵消，$Y_b(a',u,c)/Y_b(a,u,c)$ 等于盘内指数差的一半取指数再乘上半球内有限配分函数比，与 $c$ 无关，分解成立。给定上壳和零层，壳外 $p$ 的条件均值只读 $b,c$。确实给定壳后，上半球内余下站的所有 Gibbs 权独立于上侧外部，改动球内零层只改变前者。可先作有限改动的密度比，正如 02 半球稿。置
$$
    m_b(c)=E[\sigma_p\mid b,a,u,c]/\sqrt g,\qquad
                 l_{1,b,u}=m_b l_{0,b,u}.
$$
以 $p$ 为心、半宽 $h=\lfloor\delta R/10\rfloor$ 的格盒不碰零层或壳。给定该盒外记录，中心磁化绝对值由正边界中心磁化 $a_h^+$ 上盖，故
$$
            |m_b(c)|\le a_h^+/\sqrt g
                       \le C\sqrt{G(he_0)/G(2Re_0)}
                       \le C_\delta.                              \tag{1}
$$
使用整份 $l_{1,b,u}$，不需要断言 $m_b$ 与 $c$ 无关。把 $Y_b$ 或 $m_b Y_b$ 对 $b$ 求和就得到真空 $T$ 和同一枚归一化磁波 $V$，内盘缩小没有改变标记位置及磁波。

按[压缩稿 (3)](gauge.md#单标记的压缩)记 $P^u,Q^u_{ij},\mu^u_{ij},e_b,r_{bd},x_b$，并写 $\theta p=-Re_0$。则
$$
 \begin{aligned}
  \mu^u_{ij}(b,d)
     &= E\!\left[\mathbf1_{u,b,d}\,
               (\sigma_p/\sqrt g)^i(\sigma_{\theta p}/\sqrt g)^j\right],
                              \qquad i,j\in\{0,1\},\\
  |\mu^u_{ij}(b,d)|&\le C_\delta\mu^u_{00}(b,d),\qquad
   e_b(a)^2=\Pr(a\mid u,b,b).                                     \tag{2}
 \end{aligned}
$$
由给定整层后上下独立同律，第一行是对 $a,c$ 积分，第二行用 (1) 和 $Y_b^2$。常数可随行改变。特别 $\mu^u_{00}$ 是实际联合概率表。两个指标 $i,j$ 只读一枚正标记和其镜像。

## 响应的有限覆盖

固定 $u$，取 $J$ 和 $S$ 间的完整格球壳 $\Sigma$ 为半径 $t=\lfloor(1-3\delta/4)R\rfloor$ 的 $t-1<|x|\le t$，删去已在 $u$ 的站。给定 $u$ 后，$\Sigma$ 分隔 $J$ 与上下球壳。写 $\nu_u,\lambda_u$ 为给定 $u$ 后 $a$ 及 $z=\sigma_\Sigma$ 的两份边际。令
$$
     K(a,z)=\frac{\Pr(a\mid u,z)}{\nu_u(a)},\qquad
     h_b(z)=\frac{\Pr(z\mid u,b,b)}{\lambda_u(z)} .
$$
$K,h_b$ 都有 $c_\delta,C_\delta$ 两个正的共同界。确实两次比较的距离至少 $c\delta R$，两组直径至多 $C R$，给定 $u$ 只产生共同的删点和实场。按[交叉比 (3) 后的分块](../../20261211-tangent-uniqueness/box/posterior.md#任意实背景下的两组极端交叉比)即得，亦见 07 [局部收缩 (1)](../../20261211-ising-c4-07-radial-comparison/channel/block.md)。先固定 $R$ 在有限自由盒做再取无限体积，不涉及对稀有 $u$ 取极限。

于是
$$
     f_b(a):=e_b(a)^2/\nu_u(a)=\int K(a,z)h_b(z)d\lambda_u(z),
      \qquad c_\delta\le f_b\le C_\delta,
      \qquad r_{bd}\ge c_\delta .                                 \tag{3}
$$
这给[压缩稿 (6)](gauge.md#稳定性)的实际下界。对固定 $\delta$，若在 $\mu^u_{00}$ 联合律下，四个比值 $\mu^u_{ij}/\mu^u_{00}$ 可按平均绝对误差 $o(1)$ 替换，替换后 $[\widetilde\mu^u_{ij}(b,d)/r_{bd}^2]_{ib,jd}$ 逐 $u$ 半正定，就可用该稿的充分条件。这里误差不再带 $1/g$ 的放大。

还有一个与格距无关的有限维结论。每个 $u$ 下，对任意 $0<\eta<1$，全部 $e_b$ 有至多 $N(\eta,\delta)$ 个半径 $\eta$ 的欧氏球覆盖，球心可从这些向量中选。确实 $K:L^2(\lambda_u)\to L^2(\nu_u)$ 的 Hilbert–Schmidt 范数至多 $C_\delta$。在 $\|h\|_2\le C_\delta$ 上截去前 $n$ 枚奇异值以后的项，误差至多 $C_\delta^2/\sqrt{n+1}$。剩余部分在 $n$ 维有界球内。由 (3) 的正下界，$f_b\mapsto\sqrt{f_b}$ 在这族向量的二次距离下 Lipschitz，乘 $\sqrt{\nu_u}$ 回到原计数空间为等距。先取足够大的 $n=n(\eta,\delta)$ 再在有界球上取有限覆盖，每一非空小球换成真样本中心即可。此处未声称所有 $u$ 共用同一有限维子空间。

## 一条有界标量检验

取每个 $u$ 自选的两枚实对称矩阵 $F_{0,u},F_{1,u}$，满足 $\sum_i\|F_{i,u}\|_{\rm HS}^2\le1$。它们给出 $|h_i(b,u)|\le1$ 的二次响应
$$
                     h_i(b,u)=e_b^t F_{i,u}e_b .
$$
定义
$$
 \boxed{\quad
   L_{R,\delta}=\inf_F
       \sum_{u,b,d,i,j} \mu^u_{ij}(b,d)
                    \frac{h_i(b,u)h_j(d,u)}{r_{bd}^2}\, .
       \quad}                                                     \tag{4}
$$
这是有限数，$-C_\delta\le L_{R,\delta}\le0$，由 (1)–(3)。若对某列固定 $\delta\downarrow0$ 分别有 $\liminf_{R\to\infty}L_{R,\delta}\ge0$，则在已列候选前件下推出完整 C。

为证，记 $Z^u$ 为[压缩稿 (3)](gauge.md#单标记的压缩)对该 $u$ 的一项，不除以 $\Pr(u)$。$\operatorname{Sym}^2 H$ 视作对称矩阵空间，(4) 即
$$
       -L_{R,\delta}=\sum_u\|(Z^u)_-\|_{\rm op}.
$$
取前节的覆盖，把 $x_b=e_b\otimes e_b$ 换成相应球心的张量平方，保留原系数 $\mu^u_{ij}/r_{bd}^2$。每项两枚单位向量的外积变化至多 $4\eta$ 的迹范数。得到秩至多 $2N(\eta,\delta)$ 的矩阵，与 $Z^u$ 的迹距离至多 $C_\delta\eta\Pr(u)$。故 $Z^u$ 在前 $2N$ 枚奇异值以后的尾和至多这个量，由迹范数的最佳低秩逼近，或取秩 $2N$ 像的正交补投影即得。于是
$$
    \operatorname{Tr}(Z)_-\le\sum_u\operatorname{Tr}(Z^u)_-
        \le -2N(\eta,\delta)L_{R,\delta}+C_\delta\eta.            \tag{5}
$$
固定 $\eta$ 先送 $R$ 至无穷，再送 $\eta$ 至零。用[稳定性 (5)](gauge.md#稳定性)即得。这个结论只需二次响应上的最负方向，免于对指数多个负谱逐项估计。

同样可以先把 $b$ 按球心分为至多 $N$ 类，测试每类独立的两个 $[-1,1]$ 系数。此时在 (4) 先对每对类求和 $\mu^u_{ij}$，再用两个球心的亲和度作分母。若这些较强检验的下极限对任意小的固定 $\eta$ 均非负，也已足够。因为 $h_i(b,u)$ 与球心上的值相差至多 $2\eta$，而亲和度的倒数平方由 (3) 同样只变 $O_\delta(\eta)$，于是直接在 (4) 得 $\liminf L_{R,\delta}\ge-C_\delta\eta$，先消去此误差再用 (5)。

## 还缺的符号

不除以 $r_{bd}^2$ 时，(4) 由给定零层后的上下独立是条件均值平方的平均。除去一份 $r_{bd}$ 仍有符号，因 $\mu^u_{ij}/r_{bd}=\|k_{b,u}\|\|k_{d,u}\|Q^u_{ij}(b,d)$ 是 Gram 矩阵。第二份的消去没有由该独立性给出。固定环带已证明 (1)–(3) 和 (5)，没有证明 (4) 所需下极限。这里的有限覆盖压缩内盘响应，不能把壳上的其余自旋全部当成独立噪声。
