# 有号计数的二次矩趋零时，任意固定倍的正反向位移都能同时通过所有子盒

Lacia，ising-max-04（t180）。候选。用 09 [精确长度 (1)–(2)](../../20261211-ising-c4-09/projection/essential.md)（7647bac4）和[任意删量的导数 (1)](../../20261211-ising-c4-09/projection/path.md)（ab175b3d），本端[方向容量 (1)–(4)](capacity.md)及[逐点势 (1)–(4)](load.md)（f2c24132）、[倒剂量切平面 (5)](resistance.md)（9dfe7e62）。单场。下面无需厚环小量。

## 以原磁权计误差

题定实际磁切线任意正单位，非负有界紧支体窗 $v$ 严格根前，$H_i=h_i(v)=D_iJ(v)$，另有非零方向 $0\le a\le\epsilon_n v$，$\epsilon_n\to0$，记
$$
     d\mu=H\,da,\qquad m=\mu(1)>0 .
$$
$m$ 可趋零。要求[坏对 (1)](blind.md)（303270a3）的第一项，即方向的两种逐点势有共同上盖。给 $\varphi$ 逐行任取有号可测权，$|\varphi|\le1$，下设
$$
                D_{\varphi a}^2J(v)=o(m).                          \tag{1}
$$
对每个固定 $S>0$，存在两份可测位置集 $G_\pm$，$\mu(G_\pm^c)=o(m)$，使
$$
    \boxed{\quad
        F(v-S\varphi_-a+S\varphi_+a|_{G_+})<1,\qquad
        F(v-S\varphi_+a+S\varphi_-a|_{G_-})<1.
        \quad}                                                     \tag{2}
$$
这里只取可测集。因 $S$ 固定，非负性最终自动满足。允许 $S=S_n$ 充分慢趋于无穷，同时 $S_n\epsilon_n\to0$。令 $G=G_+\cap G_-$。对任一可测区域 $D$，写 $v_D=v|_D$，有
$$
  \boxed{\quad
    \left|\int_D\varphi(i) h_i(v_D)\,da(i)\right|
       \le S_n^{-1}J(v_D)+ C S_n\epsilon_n\int_D h_i(v_D)\,da(i)
                             +\int_{D\setminus G} h_i(v_D)\,da(i).
        \quad}                                                     \tag{3}
$$
同一份 $G$ 同时用于全部 $D$。

## 同一份剂量换到相反方向

记 $J(v)$ 的角正系数质量为 $\Lambda_n$，一项按全部插槽计
$$
                  Y_\pm=\sum_l(\varphi_\pm a/v)(i_l),
                 \qquad Y_0=\sum_l(a/v)(i_l).
$$
由逐点势上盖，$J(v+c a)-J(v)\lesssim m$（固定小 $c>0$，方向分式）。故
$$
       \int(e^{c'Y_0}-1)\,d\Lambda_n\lesssim m,\qquad
       \int (Y_+-Y_-)^2\,d\Lambda_n=o(m).                           \tag{4}
$$
第一式逐槽比较 $e^{c'a/v}\le1+c a/v$；第二式有两枚不同插槽的贡献 (1)，同槽项至多 $\epsilon_n m$。未假设 $\Lambda_n(1)/m$ 有界。

固定 $L=S$，取底表 $u=v-L\varphi_-a$，方向 $c_+=\varphi_+a$。若 $\int\varphi_+\,d\mu=o(m)$ 可删除有效正方向，以下也给统一方法。$H_i(u)\asymp_L H_i(v)$，沿减量用逐点势积分 $D_{\varphi_-a}\log H_i$，因局部权包含。方向首倒根有上盖，负端模趋零，由 $F(c_+)\le\epsilon_n$。设其磁谱为 $\zeta$。对每个固定整数 $k\ge1$，
$$
 \begin{aligned}
      \frac1m\int\lambda^k\,d\zeta
        &=\frac{D_{c_+}^{k+1}J(u)}{(k+1)!\,m}\\
        &=\frac{\int e^{-LY_-}Y_+^{k+1}\,d\Lambda_n}{(k+1)!\,m}
                                                       +o(1).
 \end{aligned}                                                      \tag{5}
$$
这里正负方向不交，阶乘读数与幂之差至多 $C_k\epsilon_n Y_0^k$；逐槽负乘积换指数的误差至多 $C_L\epsilon_n Y_0$，用 (4)。$k=0$ 时没有阶乘误差，等式也成立。

在指数内将 $Y_-$ 换成 $Y_+$，由 Cauchy 与 (4)，
$$
      \int\lambda^k\,d(\zeta/m)
      =\frac1{(k+1)!m}\int e^{-L Y_+}Y_+^{k+1}\,d\Lambda_n+o(1)
                   \qquad(k\ge0).                                  \tag{6}
$$
右侧是底表 $v-L c_+$ 沿 $c_+$ 的同一阶磁谱矩加 $o(1)$。这次底角和方向重叠，删去已选的 $k+1$ 枚插槽时乘积只差 $1+O_{L,k}(\epsilon_n)$，不影响 (6)。而 $v-L c_+$ 沿 $c_+$ 至根的实际长度至少为 $L+c$，因为 $F(v+c a)<1$。故 (6) 把磁谱极限的正顶压到 $1/(L+c)$。现直接用 $L=S$ 及精确长度，取正部分删法使剩余方向可加 $S$，且 $\int_{G_+^c}\varphi_+\,d\mu=o(m)$。在 $\varphi_+\le\delta_n$ 恢复被删方向，按[分块 (2)](cutdown.md)（9f7e8036）首倒根只多 $O(\delta_n+\epsilon_n)$，取 $\delta_n\to0$ 足够慢即有 $\mu(G_+^c)=o(m)$。负部分同理，得 (2)。每子列再取磁谱收敛子列即可，或者最小化每行遗漏的质量至 $m/n$ 误差。

## 同时限制

把 (2) 的两张表分别限制至任一 $D$，仍严格根前。若 $v_D$ 为空则 (3) 直接成立。否则在 $v_D$ 用倒剂量切平面，任一满足 $F((1+l)v_D)\le1$ 和 $\|l\|_\infty\le1/2$ 的实变动有
$$
               \int\frac{l}{1+l} h_i(v_D)\,dv_D(i)\le J(v_D).
$$
可先对简单变动写成有限份再一致逼近，输入按固定行磨光即可。代入两份 (2) 的相对变动 $l$，将 $l/(1+l)$ 换成 $l$ 付至多 $2l^2$，再除 $S_n$。补回遗漏的正部或负部，得 (3)。
