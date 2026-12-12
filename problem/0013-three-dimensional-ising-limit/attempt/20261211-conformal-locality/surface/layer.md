# 从加厚一层的总量控制任意内点磁对

在**完整自由半空间** $H$，记 $x=r/R$，取[磁对稿](pair.md)中的固定非负光滑体窗 $f,a$。它们各自在相应尺度有完整的内点缓冲。记
$$
                  C_H(r,R)=\operatorname{Cov}_H(M_r(f)^2,M_R(a)^2).
$$
本页从 $M_p<\infty$ 开始，先不需要 $p>2$。对任意 $0<\theta<1$，
$$
    C_H(r,R)\le C\left(\frac{x^3}{\theta}
                  +\theta x^p(1+|\log x|)\right),                  \tag{1}
$$
在 $p>2$ 时可去对数。若 $p>5/2$，还有
$$
        C_H(r,R)\le C x^3\left(\theta^{-1}+\theta M_3(N)\right)
                                      \qquad (R/r\le N).             \tag{2}
$$
常数允许依赖模板和 $M_p$，不依赖 $\theta,N$。这里不是把一层的费用直接除以面积，而是用随机删盒保留每个内端的响应。

## 一个洞

在底面取横向位置 $y$。选一枚半宽与高度都是固定大倍数 $r$ 的贴壁盒 $B_y$，使 $F_y=M_r(f(\cdot-y/r))^2$ 中各站均处于洞内并有固定比例 $r$ 的完整内点缓冲。$y$ 是物理格点位移，竖坐标为零。预备删去若干别的互不相交的贴壁盒，均与 $B_y$ 保持大固定倍 $r$ 的距离。记 $J$ 为当前图。对离平底至少 $cR$ 的固定非负光滑外窗 $a_*$，令 $A=M_R(a_*)^2$。则
$$
             0\le\operatorname{Cov}_J(F_y,A)
                     \le C(E_J A-E_{J-B_y}A).                       \tag{3}
$$

这是[表面臂稿 (2)](../../20261211-tangent-uniqueness/harnack/surface.md)的整盒删除估计。稍补充同一内窗内两站 $u,v$ 很近的情况。沿两站间线段有固定比例 $r$ 的完整缓冲，盒及缓冲可一开始选大。该稿的双副本条件铁磁图中，$K(u,v)\le C q_{1\vee|u-v|}$，由完整内盒比较。另两项交叉 Wick 配对由同一线段 Harnack 和中转式上盖于 $Cq_r K(b,c)$，$b,c$ 是两枚外站。这里即使两点较近，中转仍可使用宽 $c_f r$ 的内盒。故
$$
  \operatorname{Cov}_J(\sigma_u\sigma_v,\sigma_b\sigma_c)
        \le C q_{1\vee|u-v|}\big(G_J(b,c)-G_{J-B_y}(b,c)\big).
$$
重合时左边为零。用 $\sum_{|z|\le C r}q_{1\vee|z|}\lesssim r^3q_r$ 及非负外权求和即得 (3)。

## 一批分开的洞

在以原点为心、半宽 $\delta R$ 的底面片上取间隔 $K_0r$ 的点阵 $\mathcal Y$，包含 $0$，$\delta>0$ 足够小，$K_0$ 固定足够大。令 $a_*$ 为各 $y\in\mathcal Y$ 下外窗 $a$ 同向平移 $y$ 后的共同光滑正包络，仍有固定比例的高度和远距。令 $L=|\mathcal Y|\asymp x^{-2}$。每盒以概率 $t$ 独立删除，所余图为 $J_t$，令 $J_t^y$ 为强制 $B_y$ 未删的图。由 (3) 及对 Bernoulli 参数微分，
$$
        -\frac d{dt}\mathbb E E_{J_t} A
                    \ge c\sum_{y\in\mathcal Y}
                         \mathbb E\operatorname{Cov}_{J_t^y}(F_y,A). \tag{4}
$$
所有洞都位于厚度不超过 $C_0r$ 的底层。故由 GKS，
$$
      0\le E_H A-\mathbb E E_{J_\theta} A
        \le E_H A-E_{H_{\lceil C_0r\rceil}} A\le C x .
$$
末步将平底整体向上平移，等价于在 $H$ 里平移同一外窗。固定光滑窗的一阶界与磁矩界足以支付。

在没有洞的平底，平移不变性与 GKS 给 $\operatorname{Cov}_H(F_y,A)\ge C_H(r,R)$。顺次开启其它洞的独立删除，按[第三块估计 (4)](change.md)，
$$
      \mathbb E\operatorname{Cov}_{J_t^y}(F_y,A)
                      \ge C_H(r,R)- C t x^p(1+|\log x|) .
$$
每一项都有因子 $t$，因为当前盒只有被删时才影响该项，前序背景与本枚选择独立。所有其它洞到 $y$ 均在 $[K_0 r,2\delta R]$，故使用 (4) 时半径和缓冲均可选妥，$p>2$ 可去掉对数。将此式代入 (4) 并从零积到 $\theta$，除以 $\theta L$ 即得 (1)。若 $p>5/2$，改用第三块估计 (5)，费用至多 $C t M_3(N)x^3$，得到 (2)。
