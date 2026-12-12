# 自身取样与法向壳的伸展指数

本端 Lacia，条件证明。采用[热核宽度两侧的法向壳 (1)–(2)](window.md)、03 [热耗散与低密度截断 (4)–(9)](../../20261211-ising-c4-03-even-channel/seam/dilute.md)、[格质量比较](../../20261211-ising-c4-03-even-channel/segment/density.md)、[两种取样的回传](../../20261211-ising-c4-03-even-channel/seam/typical.md)及各自列明的上游。始终在这些候选输入适用的扇区工作。$x$ 取原点推进 Gaussian 测试固定有限张成，先取同侧。混合两侧时对每一侧分别作估计，再用正乘子平方根上的三角不等式。

## 结论

固定实际切线的单位对数轨道窗。用[壳稿 (1)](window.md#壳估计)的 $F_s,U,\Lambda,\alpha,d,\theta$，则
$$
 \boxed{\quad U(t)\le C_x\exp(-c_x t^\beta),
           \qquad
         \beta=\frac{\alpha}{2\theta+\alpha},\qquad
         \theta=3d+(1+d)(1-\alpha) .\quad}                           \tag{1}
$$
这里 $1/3<\alpha<2/3,\ d>2$，常数还可依赖这两个固定参数。$\alpha\uparrow2/3$、$d\downarrow2$ 时 $\beta$ 趋于 $1/22$。因而下列结果对任意固定 $0<\gamma<1/22$ 成立。对固定紧区间 $I$，$A\ge2$，
$$
 \boxed{\quad
  \sup_{\substack{c\in\mathbb R,\ f\in C_c^\infty(c+I)\\
                             \|f''\|_2\le1}}
       A^{5/6}\|\mathbf1_{\{A\le a\le2A\}}H_f x\|
           \le C_{x,I,\gamma}\exp(-(\log A)^\gamma) .\quad}          \tag{2}
$$
(1) 与 (2) 都允许整体横移量随标签可测变动。对每枚指定的实际切线，内部位置共同谱几乎处处，标量概率 $\nu$ 满足
$$
 \boxed{\quad
 \begin{aligned}
     \frac{\nu([y-r,y+r])}{r}\exp(-(\log(1/r))^\gamma)
          &\longrightarrow\infty &&(\nu\text{ 几乎每个 }y),\\
     \frac{\nu([y-r,y+r])}{r}\exp((\log(1/r))^\gamma)
          &\longrightarrow0 &&(dy\text{ 几乎每个 }y).
 \end{aligned}\quad}                                                 \tag{3}
$$
第二行亦可用 03 [显式高矩稿 (3)](../../20261211-ising-c4-03-even-channel/segment/gevrey.md) 的更强版本。这里同时得到自身取样、全部阈值的平均和一致法向壳。

## 热耗散

写 $r=e^{-s}$，$m=h_r*\Lambda$，$q=r\partial_y m$，$W=(|h''|^2)_r*\Lambda$，其中 $h$ 为标准 Gaussian 密度，$h_r(y)=h(y/r)/r$。前稿的 $A_y=rq$。取任意 $\lambda>0$，
$$
 X_s(\lambda)=\mathbb E_x\int\omega(y-w)\mathbf1_{\{m\le\lambda\}}W\,dy,
 \quad
 Y_s(\lambda)=\mathbb E_x\int\omega(y-w)\mathbf1_{\{m\le2\lambda\}}q^2\,dy .
$$
下文每枚 $w$ 在一段热时间内固定，可依赖标签。对 $s\ge t$ 有
$$
   X_s(\lambda)\lesssim
       \mathbb E_x\int\omega(y-w)\min(m,\lambda)\,dy
                        \lesssim \lambda^\alpha U(t).               \tag{4}
$$
第一步用 $|h''|^2\le Ch$。第二步在第 $i$ 格用
$m(y)\le C r^{-1}\sum_j e^{-c j^2}\Lambda(I_{i+j})$。把 $\min$ 分到各项，阈值随之放大至 $C'e^{c j^2}\lambda$。再用相邻权的比值和 $\alpha<1$，级数收敛。

对 $[t,\infty)$ 内任一区间 $\mathcal I$，长度 $L\ge1$，横线记其归一平均，有
$$
              \overline Y(\lambda)
                       \lesssim L^{-1}\lambda^{1+\alpha}U(t).       \tag{5}
$$
按[低密度稿 (4)](../../20261211-ising-c4-03-even-channel/seam/dilute.md#热层和总动量)取 $\Psi(0)=\Psi'(3\lambda)=0$，$0\le\Psi''\le1$，在 $[0,2\lambda]$ 为一，$[3\lambda,\infty)$ 为零。由 $|\Psi(m)|\le C\lambda\min(m,\lambda)$、$\partial_s m=-r^2\partial_y^2m$，
$$
 \partial_s\mathbb E_x\int\omega\Psi(m)
       =\mathbb E_x\int\omega\Psi''(m)q^2
                        -r^2\mathbb E_x\int\omega''\Psi(m) .
$$
用 (4) 控制两端及 $|\omega''|\lesssim\omega$ 的积分余项，后者利用 $\int_{\mathcal I} e^{-2s}ds\le1$。这证明 (5)。

## 随密度改变能量门槛

固定 $b_0$ 充分大，使 $b_0\min(\alpha,1-\alpha)>4$。在整数 $n\gg1$ 的一步，只看 $|\log\lambda|\le b_0n$。固定 $H\ge1$，置
$$
   L=(H n)^{2\theta/\alpha},\qquad R=\sqrt L,\qquad
   S_*=R r^{-3/2}\lambda^{-1/2},\qquad
   \mathcal I=[t+C_0 n,\ t+C_0 n+L] .
$$
取 $B=30(b_0+1)$、$D=6$，$C_0$ 由[壳稿 (2)](window.md#壳估计)给出，允许再增大到 $C_0>10B$。$H$ 以后才固定，令 $n$ 足够大使 $\log R\le n$。以下所有常数对这样的 $H,n$ 一致。写 $Z=n^\theta\sqrt{U(t)}+e^{-5n}$。对 $K=\sqrt{2a}$ 有
$$
 \begin{aligned}
  \|\mathbf1_{\{K>S_*\}}K A_y x\|_w
      &\lesssim_x r^{-1/2}R^{-\alpha}\lambda^{\alpha/2} Z,\\
  \|\mathbf1_{\{K\le S_*\}}K^2 A_y x\|_w
      &\lesssim_x r^{-2}R^{1-\alpha}\lambda^{(\alpha-1)/2} Z.
 \end{aligned}                                                       \tag{6}
$$
确实在 $|\log(Sr^{3/2})|\le Bn$ 内按两倍壳，用前稿 (2) 分别乘 $S$ 和 $S^2$，形成以 $S_*$ 为端点的几何级数，幂为 $-\alpha$ 和 $1-\alpha$。在两端之外只用[五分之六阶壳 (1)](shell.md)的 $C_x r^{-3/2} S^{-5/3}$，$S\ge1$。Gaussian 在远处按单位窗分割，二阶导数二次范数之和同阶。高端因此只再付 $C_x r^{-1/2}e^{-2Bn/3}$，低端付 $C_x r^{-2}e^{-Bn/3}$，边缘相交的一枚壳允许固定倍。$K<1$ 用 $\|b x\|$。由 $B,C_0$ 的选择，各项均被 (6) 中 $e^{-5n}$ 的部分支付。

取光滑 $0\le\chi\le1$，在 $[0,1]$ 为一、$[2,\infty)$ 为零，$B_y=A_y\chi(m/\lambda)$。在 $K^2$ 的型域读 $\Gamma(V,W)=[V,[K^2,W]]/2$。按[低密度稿 (6)](../../20261211-ising-c4-03-even-channel/seam/dilute.md#低密度的能量估计)及[反复估计稿 (4)](../../20261211-ising-c4-03-even-channel/seam/loop.md#一次改进)，
$$
 \begin{aligned}
   r\Gamma(A_y,B_y)&\ge
          \mathbf1_{\{m\le\lambda\}}W
            -C|q|\lambda^{-1/2}\sqrt W\,\mathbf1_{\{\lambda\le m\le2\lambda\}},\\
   \|B_y x\|_w^2&\le r^2Y_s(\lambda),\\
     r\|K B_y x\|_w^2
       &\le C\big(X_s(2\lambda)+Y_s(\lambda)/\lambda+C_x r\big).
 \end{aligned}                                                       \tag{7}
$$
只需完整位置速度等号。可在正紧 $b$ 带上先用有界乘子和链式，再按 $|A_y|+|B_y|\le C b$ 及 $x$ 的平移图撤带。将第一行实极化，含 $K^2 x$ 的项至多 $C_x r$。对 $\Re\langle K A_y x,K B_y x\rangle$ 按 $S_*$ 切开，低段将一次 $K$ 移到第一槽，用 (6) 第二行及 (7) 第二行，高段用 (6) 第一行及 (7) 第三行。配以 $r\omega$ 并在 $\mathcal I$ 平均，(4)、(5) 给出
$$
 \begin{split}
  \lambda^{-\alpha}\overline X(\lambda)
    \lesssim_x\;& Z\left[
        R^{1-\alpha}\sqrt{U(t)/L}
          +R^{-\alpha}(\sqrt{U(t)}+e^{-5n})\right]\\
       &+L^{-1/2}U(t)+ e^{-5n}.
 \end{split}                                                         \tag{8}
$$
这里交叉误差至多 $C\sqrt{\overline X(2\lambda)\,\overline Y(\lambda)/\lambda}$，含 $r$ 项用 $r\le e^{-C_0n}$。特别 $R^{1-\alpha}/\sqrt L=R^{-\alpha}$，阈值 $\lambda$ 的两种幂同时抵消。

## 格上的递推

由 $R^{-\alpha} n^\theta=H^{-\theta}$、$U(t)\lesssim_x1$，(8) 给
$$
        \sup_{\lambda,w}\lambda^{-\alpha}\overline X(\lambda)
                 \le C_x\big(H^{-\theta}U(t)+e^{-3n}\big).          \tag{9}
$$
在 $|\log\lambda|>b_0n$ 只用 $X_s(\lambda)\le C_x\min(1,\lambda)$，由 $W\le C m$ 和 $\int W=C b$ 即知。

为说明平均到任意细格的常数，记 $p_i=\Lambda([ir,(i+1)r))$，$G_s(\lambda)$ 为 $F_s$ 只取 $p_i\le\lambda r$ 的贡献。按 [03 格质量比较](../../20261211-ising-c4-03-even-channel/segment/density.md)有
$$
 \begin{aligned}
 F_s(\lambda)&\le G_s(\lambda)+\sum_{j\ge1}2^{1-j}G_s(2^j\lambda),\\
 G_s(\lambda)&\le C X_s(M\lambda)+
             C\sum_j(1+j^2)t_j^{-1} F_s(t_j\lambda),
                     \qquad t_j=c M e^{c'j^2}.
 \end{aligned}
$$
第二行取 $M$ 大且固定。若第 $i$ 格所有邻格满足 $p_{i+j}\le t_j\lambda r$，则在 $I_i$ 向两侧加 $r/2$ 的区间上 $m\le M\lambda$，这里 $c,c'$ 先取充分小。展开 $W$，对 $I_i$ 的每个取样点积分半宽 $r/2$，$|h''|$ 在 $[-1/2,1/2]$ 离零，给出第一项。若有邻格过重，以 $\omega_i\lambda r$ 计入该邻格的截断值，给出第二项。取平均后求 $\lambda^{-\alpha}$ 上确界，首行级数可和，次行第二项系数为 $O_\alpha(M^{\alpha-1})$，可吸收。任何更细格对一枚粗格的总截断贡献不超过该粗格质量与 $3\lambda$ 乘粗格长度之较小者，权在粗格内一致可比。故
$$
 U(t+C_0 n+L)\le C_\alpha
             \sup_{\lambda,w}\lambda^{-\alpha}\overline X(\lambda).
$$
权的中心按标签平移时上述逐格比较不变。

现在取 $H$ 充分大使 (9) 的总系数不超过 $e^{-2}$，再取 $n_0$ 使 $\log R\le n$ 对所有 $n\ge n_0$ 成立。令 $t_{n_0}=0$，$t_{n+1}=t_n+C_0 n+(H n)^{2\theta/\alpha}$。得到
$$
        U(t_{n+1})\le e^{-2}U(t_n)+C_xe^{-3n},
             \qquad U(t_n)\le C'_x e^{-n}.
$$
因为 $U$ 递减且 $t_n\asymp n^{1+2\theta/\alpha}$，这证明 (1)。

## 从截断均值到两种取样

给定 $0<\gamma<\gamma'<\beta$。取整数 $s\to\infty$，$r=e^{-s}$，限制 $y$ 在任意固定有界区间 $J$ 内。按自身测度 $\Lambda$ 取样时，
$$
 \mathbb E_x\int_J
    \mathbf1_{\{\Lambda([y-r,y+r])\le r e^{s^{\gamma'}}\}}\,\Lambda(dy)
             \le C_J e^{\alpha s^{\gamma'}} U(s).
$$
因为 $y$ 所属的整格都在该球内。按 Lebesgue 取样时，由[壳稿 (7)](window.md#固定宽度窗内合格)，
$$
 \mathbb E_x\int_J
   \mathbf1_{\{\Lambda([y-r,y+r])\ge r e^{-s^{\gamma'}}\}}\,dy
             \le C_J e^{(1-\alpha)s^{\gamma'}} U(s).
$$
两者均可和，故相应事件几乎处处只出现有限多次。用球的单调性在相邻整数间夹住所有半径，再将 $\gamma'$ 降至 $\gamma$。取可数个 $J$ 及指数，得到完整位置谱的共同满测结论。

限制在 $b>0$ 上时，$\Lambda$ 在每个谱点只是内部位置概率平移质心后乘 $b$。取样的满测结论对这些操作不变。按 [03 两种取样稿](../../20261211-ising-c4-03-even-channel/seam/typical.md#两个小球指数)，失败事件的谱投影在稠密测试族上为零，因而在所用扇区为零。从任意实际切线 $X$ 起取单位对数窗，在轨道标签处单位换元只改变长度与质量的固定倍。对全部 $\gamma<1/22$ 的共同结论在这些换元下保持，故也在指定 $X$ 上成立，得 (3)。

## 回到任意横窗

对 $x$ 和 $kx$ 分别用 (1) 和前稿 (7)。按 [03 区间稿 (9)](../../20261211-ising-c4-03-even-channel/seam/dilute.md#换成实际区间) 的一维 Sobolev，得
$$
  \sup_c\mathbb E_x\min(1,u\Lambda([c-h,c+h]))
      \le C_x (u h)^{1-\alpha}
            \exp\big(-c_x(\log(1/h))^\beta\big),
                  \qquad 0<h<1,\ u>0 .                              \tag{10}
$$
这里 $kx$ 仍是同侧测试，只在 (1) 证明完成后另用一次。标签依赖的 $c$ 先统一作共同实平移，再对共同参数求一阶导数，估计不变。该过程不需对所有单位向量的统一常数。

在 [03 横格稿 (5)](../../20261211-ising-c4-03-even-channel/seam/cell.md#单格估计和格数) 中写 $A=P^3$、$l=L_{\rm long}/P$、$\sigma=P^{-1}\sqrt l$，取 $J=(\log P)^{\gamma'}$。将该稿的上下切点改为 $e^{\pm J}$。大端由其[纵向积分](../../20261211-ising-c4-03-even-channel/seam/mellin.md#要估计的波)付 $O(e^{-J/4})$。小端用原稿的 $R=2l^{-1/32}$ 及粗界 $d_x(u,h)\lesssim_x uh$，取阶数 $\ge32$ 即付 $O(e^{-J/4}+P^{-1/8})$。在中段取 $R=2 e^J$，$h=C R\sigma$，$u=C R L_{\rm long}$，有
$\log(1/h)=\log P+O(J)$，$\log(uh)=O(J)$。以 (10) 代入该稿 (5)，$R\sqrt{d_x(u,h)}$ 及乘 $l^{-1/4}$ 后的积分均为 $O_x(e^{-J})$。截断尾只需固定四阶，位移和交换子项仍为 $P$ 的固定负幂。远中心的类空估计仍成立，因为 $e^J=P^{o(1)}$。变中心版本按[两种取样稿的移动中心](../../20261211-ising-c4-03-even-channel/seam/typical.md#移动中心和倍率)逐行使用。由 $\gamma<\gamma'$ 得 (2)。

这些估计仍允许随机位置概率为奇异连续。它们没有给出固定正幂的维数缺口，也没有从无原子性推出应力迹消失。
