# 用热流范数的时间积分标定磁点

采用[磁源高斯重权 (2)–(4)](source-shift.md)、[固定动量中心 (1)](source-time.md)、[大动量环磁窗 (1)–(5)](source-disk.md)、10 [热流 (3)–(4)][heat]及所列候选输入。固定实际切线 $X$，$W_{a,s}=Dq_{a,s}$ 为普通虚移磁源，记
$$
      M(s,a)=\|W_{a,s}\|^2,\qquad
      M^*(s,a)=\|e^{|\mathbf P-2as e_1|^2/(8s)} W_{a,s}\|^2 .
$$
$M(s,a)$ 对 $s$ 非增，$M^*$ 的时间导数给[高斯稿 (8)](source-shift.md)的两份耗散。以下取 $a\ge2$。

## 结论

对[大动量稿](source-disk.md)的质量窗 $f$，$a^{-2}\le t\le1$，
$$
 \boxed{\quad
   \|b_{a,t}(\cdot;f)-\overline{f(0)}G_t(\cdot-2at e_1)\|_{L^1}
     \le C_f\left(\int_0^t\sqrt{M(s,a)}\,ds
                       +a^{\beta-1}\log(2+a)\right).
       \quad}                                                       \tag{1}
$$
整份积分是普通**范数**的时间积分。这里不需要对各时间的平方范数作统一相对比较。各变量及 $G_t$ 的规范同原稿。对固定 $f$ 有
$$
  \lim_{\epsilon\downarrow0}\limsup_{j\to\infty}
               \int_0^\epsilon\sqrt{M(s,a_j)}\,ds=0
        \quad\Longrightarrow\quad
  \lim_{\epsilon\downarrow0}\limsup_{j\to\infty}
        \sup_{a_j^{-2}\le t\le\epsilon}
            \|b_{a_j,t}-\overline{f(0)}G_t(\cdot-2a_j t e_1)\|_1=0
                                                                    \tag{2}
$$
对每一 $a_j\to\infty$ 成立。所取上盖对变化的切线也统一。

## 从加权回到不加权

在 $a\sqrt s\ge1$，$h_X$ 如[时间稿](source-time.md)，$\theta=2\beta-1$，有
$$
 \boxed{\quad
    M^*(s,a)\le 4 M(s/2,a)+
       C h_X(2s)(a\sqrt s)^{\theta-2}\log^2(2+a\sqrt s).
       \quad}                                                       \tag{3}
$$
先用全平面的高斯积分
$$
     M^*(s,a)=\frac{4s}{\pi}\int_{\mathbb R^2}
               e^{-2s|\mathbf b-a e_1|^2} M(s,|\mathbf b|)\,d^2\mathbf b .
$$
这里必须用 $4s/\pi$，因为 $M(s,|\mathbf b|)$ 自带另一份 $e^{-2s|\mathbf b-a e_1|^2}$。等式来自 $W_{a,s}$ 表达式的配方和水平转动不变性。置 $b=|\mathbf b|$，在 $a/2\le b\le3a/2$ 时将 $W_{b,s}$ 换成 $W_{a,s b/a}$。两份具有相同动量中心，按[固定中心 (1)](source-time.md)，二次误差上盖为
$$
       C \sqrt{h_X(2s)} (a\sqrt s)^{\theta/2}
                  \log(2+a\sqrt s)\,|b-a|/a .
$$
误差平方的高斯积分至多为 (3) 的第二项。主项用 $M(s b/a,a)\le M(s/2,a)$。其余 $b$ 由时间稿的上盖和高斯尾支付。

上式高斯权 $4s/\pi$ 乘 $e^{-2s|\mathbf b-ae_1|^2}$ 单独积分为二，主项再用 $(x+y)^2\le 2(x^2+y^2)$，所以 (3) 中为 $4 M(s/2,a)$。

## 时间求和

回到[大动量稿 (5)](source-disk.md)。$l\le1/a$ 部分照原证明给 $C_f a^{\beta-1}\log(2+a)$。对 $1/a\le l\le t$ 的二幂档，该档费用由高斯稿 (8) 及原稿 (5) 至多
$$
        C_f l \sqrt{M^*(l,a)}
            \le C_f' l\sqrt{M(l/2,a)}
                 +C_f' l\sqrt{h_X(2l)} (a\sqrt l)^{\theta/2-1}
                                                     \log(2+a\sqrt l).
$$
首项由 $[l/4,l/2]$ 上 $\sqrt M$ 的积分支付。次项用
$\sqrt{h_X(2l)}\le C l^{-1/4-\beta/2}$ 后，$l$ 的幂是
$1-1/4-\beta/2+\theta/4-1/2=0$。求和至多 $C_f a^{\beta-3/2}\log^2(2+a)$。其余关于初值、高斯收缩及截断的步骤不变，得 (1)。

[heat]: ../../../20261211-ising-c4-10-replica-coupling/orbit/heat.md

## 径向密度的同一条件

令 $\bar m_X$ 沿用[高斯窗 (1)–(2)](source-window.md)的常数延拓。对任意实际切线序列 $X_j$ 及 $a_j\to\infty$，(2) 的前提等价于
$$
 \boxed{\qquad
   \lim_{\epsilon\downarrow0}\limsup_j
        \int_{3/a_j^2}^{\epsilon}
                 \sqrt{m_{X_j}(a_j,a_j x)}\,\frac{dx}{\sqrt x}=0 .
       \qquad}                                                      \tag{4}
$$
确实给定 $4/a^2\le s\le1$，取 $r=1/\sqrt s$ 为长度单位，$Y=X_{[r]}$。按[高斯窗 (2)](source-window.md)在单位时间应用，$a$ 改为 $a/r=a\sqrt s$，得到
$$
  \left| 2\pi s M_X(s,a)-
         \int\gamma_1(x)\bar m_X(a,2as+\sqrt s\,x)dx\right|
     \le C \frac{\sqrt s}{K_X(1/\sqrt s)}
               (a\sqrt s)^{\theta-1}\log^3(2+a\sqrt s).
                                                                    \tag{5}
$$
这是因为 $s M_X(s,a)$ 和 $\bar m_X(a,p)$ 分别是 $M_Y(1,a/r)$ 和 $\bar m_Y(a/r,rp)$ 乘 $1/(rK_X(r))$。右端开方乘 $s^{-1/2}$ 后在 $[4/a^2,1]$ 的积分至多 $C a^{(\theta-1)/2}\log^{3/2}(2+a)$，由 $\sqrt s/K_X(1/\sqrt s)\le C s^{-\theta/2}$，所余时间幂恰为 $s^{-3/4}$。

$\gamma_1$ 为一维标准高斯密度。因 $\bar m_X$ 非增，(5) 中的积分介于
$$
       \tfrac12\bar m_X(a,2as)
       \quad\text{和}\quad
        \bar m_X(a,as)+C N_X(a)e^{-a^2s/2}
$$
之间。末项开方后按 $ds/\sqrt s$ 积分为 $O(a^{\theta/2-1})$。$0<s<4/a^2$ 上 $\sqrt M$ 的积分至多 $C a^{\beta-3/2}$，由[时间稿 (1)](source-time.md)；$\sqrt{\bar m/s}$ 在同样区间亦然。故 (4) 成立的充要性已得。$X_j$ 固定时不需要另作任何跨切线的图极限。
