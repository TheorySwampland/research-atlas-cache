# 用一枚动量高斯窗恢复磁源热流

采用[磁源热流的上盖 (1)–(2)](source-cone.md)、[固定中心 (1)–(2)](source-time.md)、07 [磁源的两种矩 (1)–(3)][moment]与 10 [高频源 (1)–(3)][source]和各自候选前件。以下固定任一实际切线 $X$，取 $r\ge2$，$\theta=2\beta-1<1/2$，$N_X(r)=1/(rK_X(r))\le C r^\theta$。在真实梯度的动量表示下，记 $p=|\mathbf P|$，$P=P_1$，并令
$$
 \begin{aligned}
      &W_X(t,r)=e^{rP-r^2t}F_t,\quad
            M_X(t,r)=\|W_X(t,r)\|^2,\quad F_t=e^{-tT}\zeta ,\\
      &U_r=(C+r^2 A)^{-1}\Lambda_\infty,\quad
        m_X(r,p)=\|\Phi_{U_r}(p)\|^2/\mathsf B(rp)^2,\quad
                          \mathsf B(u)=\sqrt{2/\pi}\,K_0(u).
 \end{aligned}
$$
$K_0$ 为第二类修正 Bessel 函数，径向梯度的规范为 $d\langle U_r,A\mathbf1_{p\in dp}U_r\rangle=p\|\Phi_{U_r}(p)\|^2 dp$，见 07 实复矩稿。将 $m_X(r,p)$ 在 $p<3/r$ 处按 $p=3/r$ 的值延伸，记作 $\bar m_X(r,p)$，包括负的实 $p$。按 10 高频源的非增性及换元，对全部实 $p$，
$$
       0\le\bar m_X(r,p)\le C N_X(r),\qquad
       m_X(r,p)=N_X(r)m_{X_{[r]}}(1,rp)\quad(rp\ge3).
$$

## 结论

令 $t$ 在任意固定正紧段。位置平方的热解在梯度二次空间满足
$$
 \boxed{\qquad
   \left\| W_X(t,r)-
      \frac r{\sqrt{\pi t}} e^{-(P-2rt)^2/(4t)} e^{rP}D U_r\right\|
              \le C r^{-1+\theta/2}(1+\log r)^3 .
       \qquad}                                                      \tag{1}
$$
右侧向量只用联合乘子，不单独定义 $e^{rP}D U_r$。这是时间参数为 $t$ 的**向量**估计，无需先取内部长度的弱极限或假设一段历史的上盖。

设 $\gamma_t(x)=(2\pi t)^{-1/2}e^{-x^2/(2t)}$。范数满足
$$
 \boxed{\quad
   2\pi t M_X(t,r)=
      \int_{\mathbb R}\gamma_t(x)\bar m_X(r,2rt+x)\,dx
                     +O\big(r^{\theta-1}(1+\log r)^3\big) .
       \quad}                                                       \tag{2}
$$
因此对同一紧段上 $t\le s$，
$$
        s M_X(s,r)\le t M_X(t,r)
                     +C r^{\theta-1}(1+\log r)^3 .                 \tag{3}
$$
还没有将 (2) 右侧的固定宽高斯平均逐点换为中心值。

## 固定动量中心的反演

令 $X_1=P-2rt$，以下不再表示切线。用 10 [热流 (1)][heat]，
$$
        e^{-X_1^2/(4t)} e^{rP}D U_r
              =\int_0^\infty e^{-X_1^2/(4t)} W_X(u,r)\,du .        \tag{4}
$$
固定参数的整个乘子有界。为核对换序及积分尾，按[高斯上盖](source-time.md#实轴与换元)的同一证明，
$$
      \|e^{|\mathbf P-2ru e_1|^2/(8u)}W_X(u,r)\|
                 \le C\sqrt{h_X(2u)}(1+r\sqrt u)^{\theta/2}.
$$
其中 $h_X(2u)=\|F_u\|^2$。去权后在 (4) 多付
$$
       \sup_{x\in\mathbb R}
         e^{-x^2/(4t)-(x-2r(u-t))^2/(8u)}
               =e^{-r^2(u-t)^2/(t+2u)} .
$$
结合 $h_X$ 在两端的幂上盖，取 $L=C_0\sqrt{1+\log r}$，$C_0$ 固定充分大。乘回 $r$ 后，$|r(u-t)|>L$ 的费用至多 $C r^{-3}$。这也证明 (4) 的绝对收敛。

在 $v=r(u-t)$、$|v|\le L$ 上，
$$
       e^{-X_1^2/(4t)} W_X(u,r)
         =e^{-X_1^2/(4t)+v X_1/u-v^2/u}\Phi_X(u,rt),
               \quad \Phi_X(u,c)=W_X(u,c/u).
$$
乘子的上确界为 $\exp((t-u)v^2/u^2)\le C$。按[固定中心 (1)](source-time.md)，将 $\Phi_X(u,rt)$ 换成 $\Phi_X(t,rt)$，在 $dv$ 积分时费用至多 $C L^2 r^{-1+\theta/2}(1+\log r)$。再将乘子里的 $u$ 换成 $t$，指数只在含 $v$ 的两项中变化。对 $u$ 求导后乘子的上盖为 $C(1+|v|)^2$，可在 $X_1-2tv/u$ 上作高斯配方看出。故总费用至多 $C (1+L)^4 r^{-1+\theta/2}$。

所得乘子为 $e^{-(X_1-2v)^2/(4t)}$。将 $v$ 积分恢复到全实轴，费用至多 $C r^{-3}$，仍用 $\Phi_X(t,rt)$ 上的 $e^{X_1^2/(8t)}$ 范数上盖。全轴积分等于 $\sqrt{\pi t}$，得到 (1)。

## 径向常数

(1) 可取平方，费用至多 $C r^{\theta-1}(1+\log r)^3$。设 $\varphi$ 是与 $P$ 轴所成的角，二次项为
$$
  \frac{r^2}{\pi t}\int_0^\infty p\|\Phi_{U_r}(p)\|^2
      \int_{-\pi}^{\pi}
            e^{2rp\cos\varphi-(p\cos\varphi-2rt)^2/(2t)}
                                 \frac{d\varphi}{2\pi}\,dp .
                                                                    \tag{5}
$$
$p<3/r$ 的部分由 $\|D U_r\|^2\le C N_X(r)/r^2$ 与指数给出任意负幂。其余部分将 $\mathsf B(rp)^2$ 中的 $e^{-2rp}$ 移入角积分。令 $x=p-2rt,\ d=p(1-\cos\varphi)$，于是损失指数为
$$
                        2rd+(x-d)^2/(2t).
$$
若 $x<0$，它至少为 $2rd+x^2/(2t)$。若 $x\ge0$，则按 $d\ge x/2$ 或 $d<x/2$，可下盖为 $rd+c\min(rx,x^2)$。故 $|x|>L$ 的费用仍可取任意预定负幂，调大 $C_0$ 即可，用 $p e^{2rp}\mathsf B(rp)^2\lesssim 1/r$。在剩余段 $p\asymp r$，同样可只取 $|u|=|\sqrt{rp}\,\varphi|\le L$。

此时一致地，
$$
 \begin{aligned}
     2rd+(x-d)^2/(2t)
              &=u^2+x^2/(2t)+O((1+L)^4/r),\\
     p e^{2rp}\mathsf B(rp)^2
              &=r^{-1}(1+O(r^{-2})),\\
     d\varphi&=(1+O(L/r))\,du/(r\sqrt{2t}).
 \end{aligned}
$$
在 (5) 中对 $u$ 作高斯积分，给 $\sqrt\pi$，结果正是 (2) 的高斯平均除以 $2\pi t$。尾部可用 $\bar m_X\le C r^\theta$ 补齐。最后比较 $2rs+\sqrt s\,u$ 和 $2rt+\sqrt t\,u$，前者在 $u\ge -2r(\sqrt s+\sqrt t)$ 时较大或相等。以同一标准高斯对 $u$ 积分，用 $\bar m_X$ 非增和负尾，证 (3)。

[moment]: ../../../20261211-ising-c4-07-radial-comparison/exterior/moment.md
[source]: ../../../20261211-ising-c4-10-replica-coupling/orbit/source.md
[heat]: ../../../20261211-ising-c4-10-replica-coupling/orbit/heat.md
