# 无穷远磁源的位移差只读同一时刻

采用[固定动量中心 (1)–(4)](source-time.md)、10 [两时刻的积分 (1)–(3)][drift]、[一次位移 (1)–(4)][inc]及所列候选输入。记 $X$ 为一枚目标实际切线，$r\ge2,\ Y=X_{[r]}$。$F_t=e^{-tT}(1+T)D U_1$ 在 $X$ 的梯度闭像中，$W_X(t,b)=e^{bP-b^2t}F_t$，$M_X(t,b)=\|W_X(t,b)\|^2$，$h_X(w)=\|F_{w/2}\|^2$。本页无需假设 $M_X(t,b)$ 在大 $b$ 有界。

## 结论

沿用 10 位移稿的 $\mathcal N_Y,\mathcal L(X)$，有
$$
   \boxed{\quad
       \mathcal N_Y(r^2)=
       \frac{\sqrt\pi}{2}\int_0^\infty
           \frac{1-e^{-w}}{\sqrt w}\,M_X(w/2,r)\,dw+o(1) .
          \quad}                                                     \tag{1}
$$
误差一致于 $X$。10 两时刻稿 (3) 中的非负距离平方项自身满足
$$
               \int\|B_t-B_u\|^2d\omega_r\le C r^{2\beta-2}.
                                                                    \tag{2}
$$
因此 (1) 右侧主项的下极限至少为 $\mathcal L(X)$，取等即得 $X$ 固定。完整 C 等价于每枚实际 $X$ 上主项的下极限至多 $\mathcal L(X)$。尚缺该上盖。将 $M_X(w/2,r)$ 换为 $h_X(w)$ 时，积分就是 07 [实坐标 (4)][real]的 $\mathcal L_{\rm real}(X)$。两份积分未证相同。

## 先留两时刻

用 10 [两时刻稿][drift]的记号，略去 $X$ 下标，
$$
 \begin{gathered}
     0<v<1,\quad a=r-v/(2r),\quad l^2=v-v^2/(4r^2),\\
     w=t+u,\quad z=(t-u)/w,\quad a_t=a(1-z),\quad a_u=a(1+z),\\
     B_t=W(t,a_t)/\sqrt{h(2t)},\qquad B_u=W(u,a_u)/\sqrt{h(2u)},\\
     d\omega_r=\frac{r w}2 e^{-l^2 w-a^2w z^2}
                              \sqrt{h(2t)h(2u)}\,dv\,dw\,dz .
 \end{gathered}
$$
该稿 (1) 给 $\mathcal N_Y(r^2)=\int\Re\langle B_t,B_u\rangle d\omega_r+o(1)$。本页先证明换序及配对近似均为绝对误差。设
$$
             \rho=r\sqrt w,\quad D(w)=\min(1,1/w),\quad
              \theta=2\beta-1<1/2 .
$$
$z\in(-1,1)$ 时，双侧滑动界与[时间稿 (1)](source-time.md)给
$$
       \sqrt{h(2t)h(2u)}\le C h(w)(1-z^2)^{-\gamma},
             \qquad \gamma=1/4+\beta/2<1,\qquad
       \|B_t\|^2+\|B_u\|^2\le C(1+\rho)^\theta .
$$
按 $z,v$ 积分后的共同上盖为
$$
                 C\sqrt w\, h(w) D(w)(1+\rho)^\theta .             \tag{3}
$$
这是每一 $r$ 下可积的，因 $\sqrt w\,h(w)$ 在两端分别由 $C w^{-\beta}$ 和 $C w^{-\alpha}$ 上盖。可撤去两时刻稿要求在 $v=0$ 处预留的截断，且可把合并的平方距离单独积分。

## 固定动量中心

在 $|z|\le1/2$，两时刻对应的中心参数相同，
$$
                  c=t a_t=u a_u=\tfrac12 aw(1-z^2).
$$
由[时间稿 (1)](source-time.md)在 $s$ 介于 $t,u$ 时对 $W(s,c/s)$ 求导，另用该稿的 $h$ 对数导数上盖，
$$
       \|B_t-B_u\|\le C(1+\rho)^{\theta/2}|z|\log(2+\rho).
$$
故 (2) 左边按 $v,z$ 积分后不超过 (3) 乘
$C\min(1,\log^2(2+\rho)/\rho^2)$。这里 $|z|\ge1/2$ 的部分由 $e^{-c_0\rho^2}$ 支付，$\rho\le1$ 时直接用 (3)。在 $w\le1$ 换元 $w=\rho^2/r^2$，得到
$$
        C r^{2\beta-2}
           \int_0^\infty \rho^{1-2\beta}(1+\rho)^\theta
                            \min(1,\log^2(2+\rho)/\rho^2)\,d\rho .
$$
积分有限。在 $w\ge1$ 费用至多 $C r^{\theta-2}\log^2(2+r)$。得 (2)。

## 换成一根固定的位移

在普通配对中先消去 $h$，即用 $W(t,a_t),W(u,a_u)$。仍取 $|z|\le1/2$，两份都换成 $W(w/2,r)$。任一份的二次范数误差至多
$$
  C\sqrt{h(w)}(1+\rho)^{\theta/2}
          \left[ |z|\log(2+\rho)
                      +\rho\left(z^2+\frac v{r^2}\right)\right] .
                                                                    \tag{4}
$$
确实先将 $s$ 换成 $w/2$，保留 $c$，费用为首项。所得位移为 $a(1-z^2)$，由[时间稿第二种导数](source-time.md#结论)即 $\partial_b W$ 的上盖，再换成 $r$ 得次项。先改位移而保留两个原时间会在括号内出现 $\rho|z|$，单用该费用不会得到消失误差。

据此配对误差乘回 $rw/2$ 及指数后，按 $z,v$ 积分不超过 (3) 乘 $C\min(1,\log(2+\rho)/\rho)$。这里 $z^2$ 按高斯二阶矩，$\rho v/r^2=wv/\rho$，并用 $\int_0^1 wv e^{-l^2 w}dv\le C D(w)$。仍将 $|z|\ge1/2$ 段及换成同一配对后把 $z$ 积分扩到全直线的尾部以指数支付。与上节相同的换元表明，总误差至多
$$
                       C r^{2\beta-2}\log^2(2+r)=o(1),
$$
因为 $w\le1$ 时在 $\rho\ge1$ 恰付 $\rho^{-1}\log(2+\rho)$，积分只取到 $r$。

最后对剩下的 $z$ 积分，得
$$
        \frac{\sqrt\pi}2
           \int_0^\infty\sqrt w\, M(w/2,r)
                      \left(\int_0^1\frac r a e^{-l^2 w}dv\right)dw .
$$
内括号为 $(1-e^{-w})/w+O(r^{-2} D(w))$。这是由 $r/a=1+O(r^{-2})$ 和指数差上盖 $C v^2 w r^{-2} e^{-v w/2}$ 得到。积分误差按 (3) 至多 $C r^{\theta-2}$，得 (1)。选择结论直接由 10 [一次位移 (1)–(3)][inc]。

[drift]: ../../../20261211-ising-c4-10-replica-coupling/orbit/drift.md
[inc]: ../../../20261211-ising-c4-10-replica-coupling/orbit/increment.md
[real]: ../../../20261211-ising-c4-07-radial-comparison/exterior/moment.md
