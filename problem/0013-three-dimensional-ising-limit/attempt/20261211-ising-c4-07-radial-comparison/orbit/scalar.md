# 真迹输入的全角动量约束

Lacia，ising-c4-07。以 [metric 同向两槽 (1)](../metric/parallel.md)、[任意输出双槽](../metric/output.md) 及 [chart 同号复零点](../chart/same.md) 的物理张量推导为候选输入。先在伸缩不变概率上读。下面将用到的高角动量恒等式也可经有限时间窗下移到单条切线，方法见末节。注意这里只需高自旋，不假定任意剪切输入的绝对色散。

## 物理张量的合并

在内部空间 $J_\ell,J_t,J_w$ 的质量参数记为 $N$，输出质量为 $M$。记
$$
 \begin{gathered}
     c=t+\ell/2,\qquad A(q)=G(e^{iqx})=1-\nu(q),\\
     L=J_\ell1=-2Z\quad(\Lambda>0),\qquad
     L_r=L-J_\ell\frac{r^2}{N^2+r^2},\qquad
     T_r=Z-J_t\frac{r^2}{N^2+r^2}.
 \end{gathered}
$$
$\Lambda=\sqrt\kappa$。未平方可积的常波按[正长度稳定值](fiber.md#无需剪切平均的零质量余项)使用。令 $P_j$ 为静止系自旋投影。在 $k=a n+qe$、$l=b\bar n+r e$，$q r\ne0$、$2ab=M^2+(q+r)^2$ 时，采用 [metric 的 $1/4$ Ward 单位](../metric/contact.md)。有
$$
        \boxed{\quad
          P_j\mathcal U_{nn,\Theta}
                   =\frac{b^2}{2} P_j\nu(q)L_r,\qquad |j|>2.
              \quad}                                               \tag{1}
$$
式中 $\Theta$ 指第二槽用时空度规作迹。对 $|j|>2$，该槽关于 $l$ 是横向的，因为 Ward 右端只有真实应力。令
$$
             \bar n_+=\bar n,\qquad
             \bar n_-=\bar n+2re/b+2r^2n/b^2 .
$$
两者都与 $l$ 正交，彼此内积 $2r^2/b^2$，而且和为 $2(l+r^2n/b)/b$。故对横向对称张量 $T$，
$$
        \Theta=b^2T_{+-}/r^2
           =\frac{2r^2}{b^2}T_{nn}
                         -\frac{b^2}{2r^2}(T_{++}+T_{--}) .
$$
保持 $n$ 的零旋转把第二极化换为 $\bar n_-$ 时，$r$ 变为 $-r$，$q$ 及输出适配静止轴不变。由[真实振幅 (2)](../metric/output.md)后两项合在一起给 $-b^2 P_j\nu(q) T_r$。首项由[同向式 (1)](../metric/parallel.md)给 $b^2 P_j A(q)J_c[r^2/(N^2+r^2)]$。在此行 $P_j J_c=0$，故总和除以 $b^2$ 是
$$
    -P_j\nu(q)\left(T_r+J_c\frac{r^2}{N^2+r^2}\right)
                          =\tfrac12 P_j\nu(q)L_r.
$$
这也核对了 (1) 的号。该式未把低自旋的第二 Ward 项略掉后再读入低自旋。

## 随质量的零点

固定 $q>0$，$|j|\ge3$，$\epsilon_j=\operatorname{sgn}j$。在 $\Re r>0$，
$$
  \boxed{\quad
     P_j\nu(q)L_r
        =\left(\frac{r-q+i\epsilon_j M}{r+q+i\epsilon_j M}\right)^{|j|-2}
                                      H_{j,q}(r).
       \quad}                                                       \tag{2}
$$
$H_{j,q}$ 在每个正质量紧带内为全纯向量。具体地，固定第一根 $n$，在输出静止系取其空间方向为第一轴，$b$ 固定。写 $\tau=(M^2-q^2+r^2)/(2M)$，则 $k_\pm=\tau\pm i q$。这里极化 $nn$ 给权 $-2$ 至 $2$，第二应力已取迹，不增加角权。因此在正自旋 $j$ 上每个转动分量都有 $k_+^{j-2}$ 因子。$r=q-iM$ 时 $\tau=-iq$，$k_+=0$，而 $r^2$ 在严格下半平面。[chart 的物理张量 Taylor 展开](../chart/same.md#角谐波的两个因子)在此适用，按共同分裂的管延拓和 (1) 的实轴值辨认全纯函数即可。负自旋反号同理。由正质量紧片上的逐质量全纯版本和局部圆盘内的最大模原理得 (2)。没有对 $\nu(q)$ 本身作复动量积分。

特别地，对[小动量稿](resolvent.md)中的 $x_q=m+iq$ 及 $1\le l\le |j|-2$，$j>0$ 时在 $m=M$ 取对角值有
$$
                  P_j\nu(q) J_\ell
                         \frac{N^2}{(N^2-x_q^2)^l}=0 .             \tag{3}
$$
这是将 $r=-ix_q$ 代入后逐次施以 $(2x_q)^{-1}\partial_{x_q}$。$l=1$ 的常波按高质量窗解释，输出对角值由该稿的 $\mathcal D_I$ 定义。由[同一稿 (6)–(8)](resolvent.md#消去共振分母)的消元法还有
$$
       \|\mathbf1_I P_{\ge k+2} B_{q,k} J_\ell f\|
                         \le C_{I,k,f} q^{k+2},
       \qquad f\in C_c^\infty(0,\infty),\quad 0<q\le1 .             \tag{4}
$$
为直接核验，取 $g(N)=f(N)/N$，以 $P_m(x)$ 为其在 $m$ 的足够高 Taylor 多项式。用
$$
 \frac{f(N)}{N-x}
   =\frac{N(g(N)-P_m(x))}{N-x}
      -\frac{N P_m(x)}{N+x}
                      +\frac{2N^2 P_m(x)}{N^2-x^2}.
$$
前两项合并后 $N=0$ 附近有正确的二阶零点，$N\to\infty$ 有界；共振处分子可如该稿消去。最后一项连同所需 $k-1$ 阶导数用 (3) 消失。故 $q^{-k-2}$ 归一后在固定 $I$ 上也有强极限。

## 以单纤维迹谱支付的高自旋端点

令
$$
 \begin{gathered}
       D_1=(1+M^2)^{1/2},\qquad N_1=\nu(1)Z,\\
       \mathcal P_R=\mathbf1_{\{|j|\ge3,\ |j|-2\ge R(1+M^2)\}},
       \qquad R\ge1,\\
       H_X(s)=s^3\int_0^\infty
                       \frac{1+N^2}{(N^2+s^2)^2}\,d\rho_{0,X}(N).
 \end{gathered}
$$
在该符号下有
$$
 \boxed{\begin{aligned}
     \|\mathcal P_R D_1 N_1\|^2
                &\le \frac C R H_X(1/R),\\
     \|\mathcal P_R D_1\nu(1)L_s\|^2
                &\le \frac C R H_X(1/R)e^{-cRs},
                         \qquad 0\le s\le1 .
 \end{aligned}}                                                     \tag{5}
$$
与[06 的指数上盖 (1)](../../20261211-c4-06-exterior-response/light/exponential.md)相比，这里还保留质量能量，且只支付真实迹的低质量读数。在单条切线上 $H_X(s)$ 对 $0<s\le1$ 一致有界；对[游走测度](average.md)的积分见下一节。证明至少要求单切线的[内部型半阶上盖](../../20261211-ising-c4-02-entropy/harmonic.md#内部型)及 [02 能量式](../../20261211-ising-c4-02-entropy/balance/energy.md)，未用速度等号。

设 $W(s)=\nu(1)L_s$，$W(0)=-2N_1$。由所引能量式，$D_1 W(0)$ 是向量。固定剖面乘子 $\nu(1)$ 在质量一阶图域有界，具体由内部型对 $e^{itG(g)}$ 的上盖及相位的光滑 Fourier 展开，分 $\cos x,\sin x$ 两枚实窗处理。于是
$$
    W(s)-W(0)=-\nu(1)J_\ell\frac{s^2}{N^2+s^2}
$$
在 $\Re s>0$ 是质量一阶图值全纯函数。若 $\Re s=\eta>0$，对 $N\ge0$ 有
$$
       \left|\frac{s^2}{N^2+s^2}\right|
          \le C(1+|\Im s|/\eta)^3\frac{\eta^2}{N^2+\eta^2}.
$$
这是将分母拆成 $N\pm is$，在 $N\ge2|s|$ 直接比较，在其余区域两因子至少一个不小于 $\sqrt{N^2+\eta^2}$，另一个不小于 $\eta$。故
$$
       \|D_1(W(\eta+i y)-W(0))\|
                    \le C(1+|y|/\eta)^3 \sqrt{\eta H_X(\eta)}.       \tag{6}
$$

先把 $\mathcal P_R$ 限制在有限自旋与有界正质量段，记为 $P$，$a=\|P D_1 W(0)\|$。对 $0<\eta\le1/4$，置
$$
 B_j(s)=\frac{s-1+i\epsilon_j M}{s+1-2\eta+i\epsilon_j M}.
$$
由 (2)，在 $\Re s>\eta$ 上
$$
       (1+s/\eta)^{-5}
             \sum_j B_j(s)^{2-|j|} P_j P D_1 W(s)
$$
全纯，边界模由 (6) 控制到 $C(a+\sqrt{\eta H_X(\eta)})$。固定截断时在无穷的半圆上趋零。确实 (6) 前的估计对 $\Re s\ge\eta$ 亦给以 $C(1+|s|/\eta)^3$ 为代价的同一上盖，且有限谱段上各 $B_j$ 趋一。最大模原理给相同内侧上盖。在 $2\eta\le s\le1$ 的实轴，
$$
       |B_j(s)|^2
        =1-\frac{4(s-\eta)(1-\eta)}{(s+1-2\eta)^2+M^2}.
$$
因此
$$
       \|P D_1 W(s)\|\le
            C(1+s/\eta)^5 e^{-c R s}
                           \big(a+\sqrt{\eta H_X(\eta)}\big).
$$
取 $\eta=1/R$，$s=B/R$，$B$ 为使 $C(1+B)^5e^{-c B}<1/2$ 的固定大数，先要求 $R\ge B$。在 $0\le s\le B/R$，由同一实轴分母比较，$\|D_1(W(s)-W(0))\|\le C_B\sqrt{\eta H_X(\eta)}$。故 $a\le C_B\sqrt{\eta H_X(\eta)}$。回代上式并解除谱截断，得 (5)。$R$ 在有界区间时另用下面的直接估计。

按[质量波稿](fiber.md)及[调和能量 (2)](../../20261211-ising-c4-02-entropy/harmonic.md)，
$$
     \|D_1 N_1\|^2
        \le 2\Re\langle Z,\nu(1)Z\rangle
        \le C\langle Z,\min(1,\Lambda^2)Z\rangle .
$$
取光滑偶长度窗支在 $[0,1]$，其余弦变换 $h$ 满足 $h(0)=1$。由 $L=-2Z$ 的正长度定义，在 $\Lambda>u$ 上 $L$ 等于 $J_\ell h(uN)$。因此
$$
     \|D_1N_1\|^2\le C\int_0^1 u\,du \int |h(uN)|^2\,d\rho_{0,X}(N)
                 \le C'\int \frac{d\rho_{0,X}(N)}{1+N^2}=C'H_X(1).
$$
末步用光滑窗的迅降。$H_X(1)$ 与有界 $R$ 上的 $H_X(1/R)$ 一致可比，结合 $W(s)-W(0)$ 的实轴分母比较即给 (5) 所余区间。

## 伸缩与稀疏轨道

当[游走归约 (1)](average.md)的 $\pi$ 归一至 $\int B\,d\pi=1$，记 $A=\pi_{\rm c}/6$。按[02 的迹平均](../../20261211-ising-c4-02-entropy/balance/cone.md)，
$$
          \int H_X(s)\,d\pi(X)=\frac{\pi_{\rm c}A}{4}(1+s^2).
$$
故 (5) 可在该直积分按完整范数使用，未要求 $\pi$ 总质量有限。

更具体地，$Y=\sigma_{\log(1/s)}X$ 时
$$
 H_X(s)=\int\frac{1+s^2 N^2}{(1+N^2)^2}\,d\rho_{0,Y}(N)
                \ \le\ \int\frac{d\rho_{0,Y}(N)}{1+N^2}.
$$
末项是切线紧集上的连续非负函数，在固定集上为零。质量谱的模糊连续性及线性增长分别处理紧段和两端。若任意伸缩不变概率都集中在固定集，由长时间经验测度的弱极限得
$$
   \lim_{T\to\infty}
      \sup_{X\in K}\frac1T\int_0^T
                 e^t \|\mathcal P_{e^t} D_1 N_{1,X}\|^2\,dt=0 .    \tag{7}
$$
若一条轨道在正时间确实趋于固定集，则被积项本身趋零。这里不能把 (7) 直接作为对数角向增量的消失。真正的[全能量角尾](../../20261211-ising-c4-02-entropy/review/joint.md)取自旋乘以 $M/(1+M^2)$，(7) 只取自旋除以 $1+M^2$。而且在无穷测度上，逐纤维小量并不保证对 $\pi$ 积分后仍是小量。

## 单纤维解释

在有限中心窗上用[小动量稿 (3) 的下移](resolvent.md#零点条件下移到单纤维)。须补足的是[同向分裂](../metric/parallel.md)对平滑时间截面的使用。该稿的原始能量估计、支持及任意输出测试均先在有界能带完成，只需以 $\zeta(t)$ 乘逐纤维真空。对该稿的 (3)、(6)–(7)，所用的质量积分可在每一固定 $b_{\rm null}$ 上以 $\rho_{0,X_t}+\rho_{2,X_t}$ 代替 $dM$，因为只需质量长度 $N\le L$ 的线性上盖和固定光滑远尾。因 $\zeta$ 紧支，可在稍大的有限窗上作小菱形的有界测试及任意有界中心截断；积分以 $\|\zeta\|_2$ 支付。故仍能得到任意输出的同向等式。对 $j\ne0$ 的实际振幅，取同一份物理双槽校准，没有真实输出时的额外局域多项式。继而 (1)、(2) 到 (3) 的推导只在正质量紧片作，按可数紧片和 $\mathcal D_I$ 的图上盖返回单纤维。(5) 可以直接在该纤维的真实谱上作最大模估计，$B_j(s)$ 是由质量和自旋的强交换谱给出的乘子。

本文没有独立复核同向分裂中的完整光线极限。若仅使用抽象的两光线换轴而不增加同向色散及真实物理分裂，不能据此取得 (1)。
