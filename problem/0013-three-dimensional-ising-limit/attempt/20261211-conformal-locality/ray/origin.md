# 正长度剪切波的一次取样在质心有幂余量

Lacia。采用 02 [两位置图 (3)–(4)][graph]、[缩窗迹图 (1)][trace]、03 [一次取样矩 (1)][moment]（599acc43）及其所引上游候选。与[磁质心 (1)](../marginal/central.md)的差别是用逆质量迹的标量近似，并在正长度环去掉整团塌到质心的权。这里仅用 02 对实际迹近似的图界，不使用旧转动稿由单角零点推图阶的捷径。

在每条实际切线上取 $Z=J_t1=-J_\ell1/2$ 的正长度代表，$A_l=\mathbf1_{l<\Lambda\le2l}$。有共同的 $\delta>0$ 使
$$
 \boxed{\qquad
      \langle A_l Z,\mu(\mathbf1_{|x|\le t l})A_l Z\rangle
                         \le C l^{-1}t^\delta ,
                 \qquad l>0,\quad 0<t\le1 .
 \qquad}                                                           \tag{1}
$$
可取任意 $\delta<1/10$。因而 $|x|/\Lambda$ 有小的负阶矩。这里的概率按 $Z$ 加权，非未加权的逐样本界。

## 只读一份固定旋转图

先取 $l=1$。取 $j\ge4$，
$$
       u_R=-\tfrac12 J_\ell[(1+M^2/R^2)^{-j}],\quad
       D=(1+M^2)^{1/2},\qquad R\ge1 .
$$
记 $G_f=\mu(f)$，$\mathcal J=MS$。02 两位置图 (3) 给
$\|A_1(u_R-Z)\|\lesssim e^{-c R}$，
$\|u_R\|+\|M^2u_R\|\lesssim R^{5/2}$，且 $\mathcal J u_R=0$。取 $g=1-\chi$，其中 $\chi$ 为固定偶、光滑、紧支，$g(0)=0$，$g(x)\asymp\min(1,x^2)$。有
$$
      \|D^{-r}\mathcal J G_g u_R\|\le C_r R^5,
                              \qquad 1/2<r<1 .                       \tag{2}
$$
常数部分不贡献。以下只在这一份固定 $g$ 上用 (2)。

令 $f_t(x)=t\varphi(x/t)\chi_0(x)$，$\varphi$ 是奇的光滑有界非降函数，导数支在 $[-2,2]$，在 $[-1,1]$ 为一，$\chi_0$ 固定光滑紧支，在 $[-3,3]$ 为一。则 $|f_t|+|x f'_t|\lesssim t$，
$f'_t\ge\mathbf1_{|x|\le t}-C t$，$|f'_t|\le C$。02 两位置图 (4) 取一次柱 $G_{f_t}$，给
$$
 \begin{aligned}
 \langle u_R,\mathcal B(f_t,g) u_R\rangle
       &=2\Re\langle G_{f_t}u_R,\mathcal J G_g u_R\rangle,\\
 \mathcal B(f_t,g)
       &=G_{x f'_t g'-(f_t g)'}+G_{f'_t}G_g+G_{g'}G_{f_t}
         \ \ge\ \mu(\mathbf1_{|x|\le t}) G_g-Ct .
 \end{aligned}
$$
因 $G_1=1$，其中 $\mathcal B(f,1)=0$。项 $f'_t g$ 的一致上盖用 $|g(x)|\le C|x|$。质量型公式给 $\|D G_{f_t}u_R\|\lesssim R^{5/2}$，普通范数多收 $t$。插值到 $D^r$，由 (2) 有
$$
       \langle u_R,\mu(\mathbf1_{|x|\le t})G_g u_R\rangle
                    \le C_r R^8 t^{1-r}.
$$
左侧非负，可先限 $A_1$，取 $R=C\log(2/t)$ 后换回 $Z$，得对任意 $\beta'<1/2$ 上盖 $C_{\beta'}t^{\beta'}$。陈述中的 $1/10$ 不需对缩小的 $f_t$ 作一致转动图上盖。

## 去掉较远样本的权重

在 $A_1$ 上若 $G_g\le c L^{-2}$，$L\ge1$，则 $\mu(x^2\mathbf1_{|x|\le L})\le1/2$，只须取 $c$ 足够小。因此 $\mu(x^2\mathbf1_{|x|>L})\ge1/2$。按 03 一次取样矩 (1) 的严格超过 $5/2$ 次尾，后一项在 $A_1Z$ 上的期望至多 $C L^{-1/2}$。在其余谱点上用刚得的带权估计。合计为
$$
             C_{\beta'}(L^{-1/2}+L^2 t^{\beta'}).
$$
取 $L=t^{-2\beta'/5}$ 得 $t^{\beta'/5}$。任意 $l$ 按长度换单位即得 (1)。

[graph]: ../../20261211-ising-c4-02-entropy/front/graph.md
[trace]: ../../20261211-ising-c4-02-entropy/pencil/trace.md
[moment]: ../../20261211-ising-c4-03-even-channel/ray/moment.md
