# 穿孔量中两枚真实原子的余重

Lacia，ising-06，v1，2026-12-12 UTC。用 t16w [两团定位 (1)](../../20261211-conformal-locality/marginal/capture.md)（b73a4938）、[临界域消去 (2)、(5)](../../20261211-conformal-locality/marginal/compact.md)（42187f65）和[穿孔 (1)](../../20261211-conformal-locality/marginal/puncture.md)（5cbe7759）的候选输入。与 t16w [普通输出的重原子](../../20261211-conformal-locality/marginal/heavy.md)（40b39c24）互补。本页直接限制严格降频**以前**的 $Z$，允许精确两位置有任意质量。全页不使用等虚度首项。

## 选定两侧的窗

沿用[环带稿](annulus.md)的 $\mu,\rho,\rho_t,\Lambda,\tau$，取 $L\Subset(0,\infty), U\Subset(0,1)$ 为非空开段。长度 $\Lambda\in L$、权 $t\in U$ 的两点位置为
$$
      x_-(\Lambda,t)=-\Lambda\sqrt{t/(1-t)},\qquad
      x_+(\Lambda,t)= \Lambda\sqrt{(1-t)/t}.
$$
取 $B_\pm\Subset\pm(0,\infty)$ 为分别包含全部对应位置及其闭包的开段。也可先定两侧窗，再在满足开条件的地方缩小 $L,U$。记
$$
 \begin{gathered}
    m(d)=\sqrt{d K_X(d)},\quad \delta=\beta-1/2<1/4,\quad
    Q=\inf_{t\in U}W_2(\rho,\rho_t),\\
    A_\pm(r)=\int_{\Lambda\in L}
        \mu^{\otimes2}\{x,z\in B_\pm:\ 0<|x-z|\le r\}\,d\tau ,
             \qquad A=A_-+A_+ .
 \end{gathered}
$$
给定 $0<\epsilon<1$，令 $H(d,\epsilon)$ 为下列谱事件的 $\tau$ 质量。

* $\Lambda\in L,\ Q<d,\ \#\mu>2$。
* 存在 $t\in U$ 使 $W_2(\rho,\rho_t)<d$，并有两枚真原子 $a_\pm\in B_\pm$，权为 $u_\pm=\mu\{a_\pm\}$。写 $t_-=1-t,\ t_+=t$，要求
    $$
       |a_\pm-x_\pm(\Lambda,t)|\le C_0 d,\qquad
       u_\pm\le t_\pm+C_0d^2,\qquad
                        0<1-u_--u_+\le\epsilon .
    $$
$C_0$ 固定充分大。涉及的原子可以对 $\mu$ 取样并以正条件概率判定存在性，$t$ 的存在也可在谱测度的完备化中解释。下文只需小于某个固定常数的 $\epsilon$，两枚所选权均离零。只在一侧有异点上盖时，可单取那一侧的 $A_\pm$，事件相应只要求该侧一枚原子，末条换为 $u_\pm\ge t_\pm-\epsilon$。

## 穿孔下界

固定任一实际切线 $X$，令 $D_X(r,w)=r\Lambda_{X,a}(r,rw)$。若它在内段未恒为零，且
$$
                             A(r)=o(m(r)^{-4}),                      \tag{1}
$$
则可取 $\epsilon(d)\to0$，使某个 $c>0$ 对全部充分小 $h$ 满足
$$
 \boxed{\quad
  c\le m(h)\sum_{j\ge0} m(d_j)\sqrt{H(d_j,\epsilon(d_j))},
                                   \qquad d_j=2^{-j}h .
       \quad}                                                        \tag{2}
$$
若 $A(r)\le C r^a$ 且 $a>4\delta$，则可对任意
$$
                   0<\zeta< \frac{a-4\delta}{1+a/2}
$$
取 $\epsilon(d)=d^\zeta$。式 (1) 与上述幂上盖都允许把 $A(r)$ 改为[环带读数](annulus.md#结论)之和，其中幂上盖只需某个 $4\delta<a<2$。这是因为将 $0<|x-z|\le r$ 分成二幂环后，$k$ 在归一环 $[1/2,1]$ 有正下界，$m$ 的滑动下幂允许逆四次方求和。

可把 $\epsilon(d)$ 选为非降函数。写 $R(d)=m(d)^4H(d,\epsilon(d))$，则
$$
 \boxed{\qquad
      \limsup_{d\downarrow0}R(d)>0,\qquad
      \limsup_{d\downarrow0}R(d)<\infty
              \ \Longrightarrow\ \liminf_{d\downarrow0}R(d)>0 .
       \qquad}                                                       \tag{3}
$$
特别地，若 (1) 在一组这样的开窗成立，而在此长度段上 $Z$ 只见到精确两位置、至多一枚真原子加任意连续背景、或任意两枚真原子的总权有共同上限 $1-\epsilon_0<1$ 的混合，则该切线的缺陷为零。

## 普通测度上的分裂

置 $m_*(d)=\tau\{\Lambda\in L,\ Q<d,\ \#\mu>2\}$。有仅依赖紧窗的 $C_1,C_2$，使
$$
       m_*(d)\le H(d,\epsilon)+
                          C_1\epsilon^{-1} A(C_2 d/\sqrt\epsilon)
                                                                    \tag{4}
$$
在 $\epsilon$ 与 $d/\sqrt\epsilon$ 充分小时成立。固定一份 $W_2(\rho,\rho_t)<d$ 的见证，按运送计划把 $\mu$ 分成来自两端的质量 $t_\pm$。位置单位换回后总平方代价 $\le C d^2$。取 $r=C_2 d/(2\sqrt\epsilon)$，$C_2$ 充分大。以两端为中心的半径 $r$ 闭球各含质量 $w_\pm\ge t_\pm-\epsilon/8$。两球分离且各自包含在 $B_\pm$，半径小于两端间距的四分之一。每球从异侧运入的质量至多 $C d^2$。

在一枚这样的球中，严格异点的双样本质量为
$$
       w^2-\sum_x\mu\{x\}^2
                      \ \ge\ w\left(w-\sup_x\mu\{x\}\right),
$$
和、上确界都限该球。若两球的这份质量均小于 $c_0\epsilon$，$c_0$ 固定充分小，则各有一枚原子，权至少 $t_\pm-\epsilon/4$。异侧运入上界给权的上界，且该原子从本侧接收至少一份固定正质量，故它到相应端点的距离至多 $C_0 d$。由 $\#\mu>2$ 得总余重严格为正。这就是 $H$ 所用事件。在补集至少一球贡献 $c_0\epsilon$ 给 $A(2r)$ 的被积函数，积分给 (4)。单侧证明相同。

若 $A(r)\le C r^a$，式 (4) 误差乘 $m(d)^4$ 后至多为 $C d^{a-4\delta-\zeta(1+a/2)}$。仅有 (1) 时，取
$$
       E(d)=\sup_{0<r\le C_2\sqrt d}m(r)^4 A(r),\qquad
       \epsilon(d)=\max\{d,E(d)^{1/(2+2\delta)}\}.
$$
因滑动上幂，误差乘 $m(d)^4$ 后至多为 $C E(d)\epsilon(d)^{-1-2\delta}=o(1)$。两种选法均使
$$
       m_*(d)\le H(d,\epsilon(d))+o(m(d)^{-4}) .
$$

## 按真实磁幂求和

按所引穿孔稿，$D_X$ 非零给出以 $m_*(d_j)$ 替代 $H$ 的 (2)。这是先在严格负转移的输入图按二幂望远镜求和，可和时精确两位置的极限在正纵频输出为零。以 (4) 分裂后，全部误差在 (2) 右边至多
$$
                   o(1)\sum_{j\ge0}\frac{m(h)}{m(d_j)}=o(1),
$$
由 $\alpha>1/2$ 的滑动下幂。得到 (2)。$H(d,\epsilon(d))$ 非降。令 $A_h=\sup_{0<d\le h}R(d)$，若有限，置 $s_j=m(d_j)/m(h)$，则 (2) 的各项至多
$$
             \min\{s_j\sqrt{R(h)},\,s_j^{-1}\sqrt{A_h}\}.
$$
$R(h)=0$ 导致整和为零。否则在 $s_j$ 首次达到 $(A_h/R(h))^{1/4}$ 处分段，按滑动下幂向两边求和，一步比率有共同上盖，故 $c\le C(A_h R(h))^{1/4}$。这给 (3)。

**范围。** 本页从普通谱测度删去精确两位置，并把剩余谱逼到有两枚真重原子的部分。未证明实际模型满足 (1)，也没有排除其余质量始终正而随层趋零。无需把单独的真原子投影送入质量图。
