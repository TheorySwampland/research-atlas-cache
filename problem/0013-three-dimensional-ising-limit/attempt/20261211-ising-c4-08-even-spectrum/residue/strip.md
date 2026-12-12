# 全开条带的轨道积分与竖线上的增长

本端 ising-c2-08，Lacia。沿用[磁点内函数 (1)–(9)](inner.md)的三维临界模型、端点平衡及小幂回归。增加 02 [全角的参照热波 (3)–(4)][matrix]、[有限竖线的参照 (5)–(6)][average]、[复距离归一微分 (4)][ward]、[闭扇区的共同包络][sector]和各自候选前提。表中 $P_X(r,w)$ 为 t16w [线段式 (1)][single]的双原函数。

## 开条带

取非固定集非空时的不变 Radon 测度 $m_*$，在整条开带 $0<\Re w<1$ 可定义
$$
           \Pi(w)=\int P_X(1,w)\,dm_*(X).
$$
函数全纯且 $\Pi(w)=\Pi(1-w)$。更准确地，取任意 $r_0<p<1$，其中 $r_0$ 为 02 回归包络的共同小幂。$I$ 为任意正紧段，$D$ 为开带任意紧集。对整数 $j,k\ge0$ 有
$$
 \boxed{\qquad
        \int\sup_{r\in I,\ w\in D}
             |(r\partial_r)^j\partial_w^k P_X(r,w)|^p\,dm_*<\infty .
 \qquad}                                                            \tag{1}
$$
实竖线参数上的增长可取
$$
 \boxed{\qquad
       0<\Pi(1/2+is)\le C_p (1+|s|)^{\max(2+p,4p)}.
 \qquad}                                                            \tag{2}
$$
这里的上盖离排除 02 [至少线性增长 (2)][average]还远。以下先证紧片，再用半平面的高频界给 (2)。

## 同一个比较参数下的两个对角

沿用内函数稿的 $W_*,H_0$ 和 02 [复距离稿][ward]的 $\Omega_X$。有
$$
       U_*(X)= W_*(X)+H_0(X)+\widetilde\Omega_X,\qquad
                         U_*^{r_0}\in L^1(m_*),
$$
其中 $\widetilde\Omega_X$ 可取 02 [闭扇区稿][sector]的共同可测上盖，各量均有界。参数的指数可按所需任意小幂损失预先减小。选择常数 $1/2<d_-<\alpha\le\beta<d_+<3/4$，其中 $\alpha,\beta$ 为严格滑动幂。取比较维数 $d$ 为 $-K'_X(1)/2$ 投影到 $[d_-,d_+]$ 的值，整页对同一条 $X$ 固定这一个 $d$，包括对两个不同的距离。由 02 [有限表控制][average]有 $|2d+K'_X(1)|\le C H_0(X)$。

写 $f(v)=e^{2dv}K_X(e^v)$，$s=(w-1/2)/i$，$d\omega(u)=du/(4\pi\sqrt{u(1-u)})$，$B(u,t)=\log(u(1+4t^2))/2$。令
$$
 \begin{aligned}
 E_{d,X}(r,w)=r^{-2d}\bigg[
      &\tfrac14 f'(\log r)-
                 \int f'(\log r+B(u,0))\,d\omega(u)\\
      &+4\int_0^s\frac{s-t}{1+4t^2}
                  \int f''(\log r+B(u,t))\,d\omega(u)\,dt
                          \bigg] .
 \end{aligned}                                                       \tag{3}
$$
这里 $u\in(0,1)$。在 $|\Im s|<1/2$ 内沿直线段积分，$\Re(1+4t^2)>0$，取主支。对 $r$ 在正紧段的小复邻域和 $w$ 在开带紧片，有
$$
            |E_{d,X}(r,w)|\le C_\eta U_*(X)^{1-\eta}
                                                                    \tag{4}
$$
对任意充分小的 $\eta>0$ 成立。确实 02 [复距离 (4)][ward]给 $f'$ 和 $f''$ 在 $|\Im v|\le\theta_0<\pi/2$ 的界
$$
      C_{\eta,\lambda} U_*(X)^{1-\eta}
                 e^{(2(d_+-d_-)+\lambda)|\Re v|}.
$$
从该稿 $G_X(t)=tK_X(t)/(2\pi)$ 换回时，$d$ 与校准常数加 $1/2$ 的差由 $H_0$ 控制，单独的 $G_X$ 用磁谱粗界。取 $\lambda$ 使指数小于一，即在 $u=0$ 可积。这里对复距离不取二点的对数。在 $r=1$ 和整条 $w=1/2+is,\ s\in\mathbb R$，(3) 还有 02 [统一上盖][average]给出的 $C(1+|s|)H_0^{1-\eta}$。

令 $W_a(T)$ 取[截锥稿的短长度投影](cone.md#指数加权的参考长度尾)，依赖于 $d$，允许复参数 $\Re a>0$。下式的内积在 $dT$ 和内部空间上取。由 02 [参照式 (3)–(4)][matrix]及[竖线修正 (5)][average]，
$$
 \begin{aligned}
      A_{d,X}(r,w)&:=P_X(r,w)+E_{d,X}(r,w)\\
            &=2\sqrt\pi\int_0^\infty l^{1/2} e^{-r^2l}
                   \langle W_{\bar w/(4l)},W_{(1-w)/(4l)}\rangle\,dl .
 \end{aligned}                                                       \tag{5}
$$
实 $r>0$ 先按距离换元得 (5)，因为在单位距表达式的 $f(v)$ 换为 $r^{-2d}f(v+\log r)/K_X(r)$，再乘回 $K_X(r)$ 即是 (3)。由 02 竖线稿中的 $G_{a,T}$ 上盖，(5) 右端在 $\Re r^2>0$ 的正实邻域以及 $0<\Re w<1$ 上局部全纯。左端在这一小复邻域内亦全纯，故可从竖线延拓。

置 $a_1=2\Re w,\ a_2=2(1-\Re w)$，$s_i=\Im w/a_i$，$r_i=\sqrt{a_i\Re(r^2)}$。在 (5) 中用 Cauchy，
$$
       |A_{d,X}(r,w)|^2
            \le (a_1a_2)^{3/2}
                    \prod_{i=1}^2 A_{d,X}(r_i,1/2+is_i).
                                                                    \tag{6}
$$
每个因子非负。事实上第一槽平方项用 $l=a_1l'$，$\bar w/a_1=1/2-is_1$。第二槽同样用 $a_2$。这里必须在两个尺度保留原来的 $d$，不能在各自的单位距重新选根。用[内函数稿 (6)–(9)](inner.md#从一个点传至有限段)可对 $r_i$ 固定正紧段及 $s_i$ 有界得到
$$
          |P_X(r_i,1/2+is_i)|
                      \le C_\eta (W_*+H_0)^{1-\eta}.
$$
具体在该稿 (6) 取 $R=r_i\sqrt{1+4s_i^2}$，最后乘回 $K_X(r_i)$ 即行。由 (4) 和 (6)，在所述复紧片上 $|P_X(r,w)|\le C_\eta U_*^{1-\eta}$。Cauchy 给全部固定阶导数，取 $(1-\eta)p>r_0$ 即得 (1)。一次绝对可积及积分的全纯性同时得到。

## 整条实轴上的共同图界

用[内函数稿 (3)–(5)](inner.md#半平面的内函数)，在该节总取 $R=1$，省去 $R$ 参数。存在 $\eta_0>0$ 和 $C$ 使 $S_X$ 全纯延到 $\Im z>-\eta_0$，在 $|\Im z|\le\eta_0/2$ 模至多 $C$，与 $\Re z$ 及切线无关。下面给出固定宽度的理由。

令 $l(x)=(1+x^2)^{-1/2}$。对实 $x$，当 $|z-x|\le\eta_0$ 时，$l(z)/l(x)$ 落在 $1$ 的 $C\eta_0$ 邻域内。因
$$
       K_X(l(z))=K_X(l(x))\,K_{\sigma_{\log l(x)}X}(l(z)/l(x))
$$
及磁谱上盖，右边第二因子在这个邻域中与一的差小于 $1/2$，只需选小固定 $\eta_0$。因而 $g_X(z)=\log K_X(l(z))$ 的实轴支可延到整条窄带，且 $|g_X(z)-g_X(x)|\le C$。在上侧由 Poisson 公式，
$$
         \left|2\log|O_X(x+i y)|-g_X(x)\right|\le C
                           \qquad(0\le y\le\eta_0),
$$
因为实轴上 $|g_X(x+t)-g_X(x)|\le C\log(2+|t|)$，由二点对数导的一致界及 $l$ 的比值给出。通过 $O_X(z)=e^{g_X(z)}/\overline{O_X(\bar z)}$ 延到下侧，仍有同一模上盖和下盖。对 $\chi_X(x-i y)$，$0\le y\le\eta_0<1/2$，长度指数是收缩，故
$$
       \|\chi_X(x-i y)\|^2\le
                K_X\!\left(\frac{\sqrt{1-y}}
                                   {\sqrt{(1-y)^2+x^2}}\right)
                     \le C K_X(l(x)).
$$
这就给 $S_X$ 在下侧的上盖，上侧已是收缩。特别各固定次普通实导数在全轴有共同上盖。

## 逐段积分与增长

写 $k(y)=k_X(1,y)$。对 $N\ge2$ 及任意 $0<p<1$，
$$
       \int_N^{2N} k(y)\,dy
                    \le C_p N^{1+p} k(0)^p .
                                                                    \tag{7}
$$
取 $B(t)=S_X(t)-S_X(0)$，有 $\int\|B(t)\|^2 dt/t^2=2\pi k(0)$。在 $|t-y|\le1$ 的部分，对[内函数稿 (5)](inner.md#每个实边点上的同一平方)使用一阶导数，按该稿 (7) 的消矩插值及上节的共同导数界，所得上盖为
$$
          C_p\left(\int_{y-2}^{y+2}\|B(t)\|^2 dt\right)^p .
$$
在 $|t-y|>1$ 的部分，按三角不等式给 $C\|B(y)\|^2+C\int_{|t-y|>1}\|B(t)\|^2dt/(t-y)^2$。这几个量均有共同粗界。对 $y\in[N,2N]$ 积分时，未取 $p$ 次幂的局部二次量及后两项的积分均至多 $C N^2 k(0)$。确实 $|t|\le4N$ 时用 $(t-y)^{-2}\mathbf1_{|t-y|>1}$ 的一次范数，再用 $1\le16N^2/t^2$。其余 $|t|>4N$ 时用 $|t-y|\ge |t|/2$ 即可。用共同粗界先把后两项也改成 $p$ 次幂，再用积分 Hölder 即得 (7)。

对 $p>r_0$，有 $\int k_X(1,0)^p dm_*<\infty$，见[内函数稿 (8)–(9)](inner.md#从一个点传至有限段)。由不变性和该稿 (6)，
$$
         \Pi(1/2+i y/2)
                   =\tfrac12(1+y^2)\int k_X(1,y)\,dm_* .
$$
因此
$$
             \int_N^{2N}\Pi(1/2+i y/2)\,dy\le C_p N^{3+p}.
                                                                    \tag{8}
$$

为从段积分回到单点，用 02 [模图单调的竖线式 (1)][vertical]。对单条切线，$y>0$ 时 $(P_{y/2}(X)-p_{1/2}/4)/y$ 非减，$p_{1/2}=-K_X'(1)/2$。若直接积分该常数，在无穷测度时会出错。取 $y\le y'\le2y$，有
$$
       P_{y/2}(X)\le \frac y{y'} P_{y'/2}(X)
                           +(1-y/y')p_{1/2}/4.
$$
选 $r_0<p'<p$。由 (7) 的证明同样有单点上盖
$$
       k_X(1,y)\le C_\epsilon
          \min\{1,((1+y^2)k_X(1,0))^{1-\epsilon}\}.
                                                                    \tag{9}
$$
确实在 $[y-2,y+2]$ 上二次量至多为 $C(1+y^2)k_X(1,0)$，远段 $(t-y)^{-2}\le C(1+y^2)/t^2$，用该局部消矩插值和共同粗界即可。取 $\epsilon$ 充分小使 $p'/(1-\epsilon)<p$。

固定 $y\ge2$，在[内函数稿 (6)](inner.md#每个实边点上的同一平方)取 $R=1,\ Z=\sigma_{-\log\sqrt{1+y^2}}X$。还需以下导数界
$$
                \int|\dot{\mathcal H}_y|\,dm_*\le C y .
                                                                    \tag{10}
$$
确实由 02 [有限表 (3)][average]对 $Q_X''$ 的上盖及该内函数稿的导数公式，左端至多为常数乘
$$
       (1+y^2)\int\frac{|d_y(t)|^2 e^{\lambda|d_y(t)|}}{(t-y)^2}dt ,
              \qquad d_y(t)=\tfrac12\log\frac{1+y^2}{1+t^2} .
$$
取 $t=yz$，在 $|z-1|\le1/2$ 时 $|d_y(t)|\le C|1-z|$，其余 $z\ne0$ 时 $|d_y(t)|\le|\log|z||$。取 $\lambda<1$ 即得 (10)。特别 $P_{y/2}$ 的负部有 $O(y)$ 的积分上盖。

令 $M=4/(1-\epsilon)$。先在 $k_X(1,0)<y^{-M}$ 的部分，由 (9) 得
$$
 \begin{aligned}
     &\int (1+y^2) k_X(1,y)\mathbf1_{\{k_X(1,0)<y^{-M}\}}dm_*\\
     &\qquad\le C_\epsilon y^{4-2\epsilon-M(1-\epsilon-p')}
                                  \int k_X(1,0)^{p'}dm_*
                       \le C_p y^{4p}.
 \end{aligned}
$$
所以在这部分 $\int (P_{y/2}(Z))_+\,dm_*(X)\le C_p(y^{4p}+y)$，其中导数用 (10) 和不变性支付。剩余部分测度至多 $C y^{M p'}\le C y^{4p}$。只在这个剩余集上对 $Z$ 用模图单调比较，常数项可直接用共同上盖，另一项只保留 $(P_{y'/2}(Z))_+$ 并用不变性扩至全空间。再对 $y'\in[y,2y]$ 作平均，用 (8)、(10) 即得 (2)。这里不需要任何定量的 $m_*$ 总质量上盖。

## 有号积分的适用范围

由 (8)，任意 $\eta>0$ 有
$$
       \int_\mathbb R
          \frac{\Pi(1/2+is)}{(1+|s|)^{3+r_0+\eta}}\,ds<\infty .
$$
用 (10) 仍可将分子改为 $\int|P_s|\,dm_*$。各闭内子带若离边距离固定，(3) 的复距离上盖同样至多线性乘可积包络。确实在 $s$ 从零走直线段时，$|1+4t^2|\asymp1+|t|^2$，$\arg(1+4t^2)$ 离负实轴有共同正余量，可重复 (4) 的证明和 02 [统一上盖][average]的末步积分。因而在每个固定 $0<\sigma<1$，(6) 还将上述竖线的加权绝对可积性传至 $\sigma+is$，并允许 $\sigma$ 在任一内紧段取一致积分上界。此处是一致的积分上盖，未把 $\sigma$ 的上确界移到 $s$ 积分之内。

[matrix]: ../../20261211-ising-c4-02-entropy/ray/matrix.md
[average]: ../../20261211-ising-c4-02-entropy/glide/average.md
[ward]: ../../20261211-ising-c4-02-entropy/isolate/ward.md
[sector]: ../../20261211-ising-c4-02-entropy/isolate/sector.md
[vertical]: ../../20261211-ising-c4-02-entropy/glide/vertical.md
[single]: ../../20261211-conformal-locality/light/single.md
