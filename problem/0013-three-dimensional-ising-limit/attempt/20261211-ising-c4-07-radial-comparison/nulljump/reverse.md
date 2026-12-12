# 有符号质量变换控制剩余谱的二阶截尾

Lacia，ising-c4-07。采用[整锥标准部分](../orbit/entropy.md#整锥内的标准部分)、[任意损失的内部标架与共轭](../metric/front.md#标准部分上的指数矩)、[02 的有符号质量轴 (5)](../../20261211-ising-c4-02-entropy/ray/speed.md#带符号的质量轴)的证明、[三半阶传递](../orbit/deficit.md#正算子比较)和各自的候选前提。取伸缩不变概率，$A>0$，$K_*<\infty$。这里只在整未来锥的标准部分取模群。圆周率记 $\pi$。

## 结论

把单迹内部标签归一为单位向量 $v=v_\ell/\sqrt A$。按[谱律](../orbit/entropy.md#一条有界向量条带)有 $Ev=v$，$L=D_+-D_{\rm g}$ 的概率谱律为 $\rho$，
$$
          \rho(-d\lambda)=e^{-2\pi\lambda}\rho(d\lambda),
               \qquad \int\lambda\,d\rho=64K_*.
$$
记 $T(R)=\int_{|\lambda|\le R}\lambda^2 d\rho$。则对充分大 $\xi$，
$$
 \boxed{\displaystyle
 T(\xi/2)+\xi\int_{\lambda>\xi}\lambda\,d\rho
    \le 128K_*\,\xi-{\mathcal D(\xi)\over A}
                +C\left(1+\sqrt{(1+T(\xi/2))\log \xi}\right).}
  \tag{1}
$$
若已知对某个 $\epsilon>0$ 有 $\int |\lambda|^{1+\epsilon}\,d\rho<\infty$，则 (1) 末尾的误差可换为 $O(1)$，见[干涉项](interference.md)。特别在[类时双迹反交换分支 (3)](form.md#从全轴反演)，有
$$
 \boxed{\displaystyle
       T(\xi/2)+\xi\int_{\lambda>\xi}\lambda\,d\rho
                     \le {384 K_*\over\pi}\log\xi+O(1).}
   \tag{2}
$$
故单迹波属于 $\operatorname{Dom}|L|^{1-\epsilon}$，$0<\epsilon<1$ 任意。本页不直接推出一阶算子域。

## 从长度向质量再回到长度

在几何伸缩的内部质量坐标 $L^2(\mathbb R_+,dM;\mathcal V)$，整锥标准投影 $E$ 和模余量 $L$ 为内部常算子。楔模共轭去掉横动量反射后记为 $C_W$，它是保持真长度 $\Lambda$ 的反酉，在几何质量坐标为常反酉，$C_W v=v$。确实在正质量上按平移分解，$C_W$ 去掉外部变量的反射后与零旋转、纵推进、几何伸缩相容。这三个变换依次使它与横动量、纵动量、质量无关。迹的两个张量指标经楔反射后取迹无号。整锥模共轭 $J_+$ 的内部反酉在标准部分记为 $C_+$。由[内部共轭 (4)](../metric/front.md#标准部分上的指数矩)，
$$
                C_+ L C_+=-L,\qquad
                C_+ e^{-\pi L}v=-v,\qquad C_+ v=-e^{-\pi L}v .
$$
几何质量波 $f(M)$ 在整锥模伸缩的质量坐标变为 $M^{iL} E f(M)$，因为 $D_+$ 比几何伸缩多 $L$。$C_+$ 与 $M^{iL}$ 交换，兼用反线性及 $L$ 反号。

设 $S=C_+ E C_W$，是从全部内部标签到标准部分的线性压缩。令 $\widehat U f$ 是整轴质量波，略去一个无关相位，对 $M>0$ 定义
$$
        (\widehat U f)(M)=2^{-1/2}M^{iL} E f(M),
         \qquad
        (\widehat U f)(-M)=-2^{-1/2}M^{iL} S f(M).
   \tag{3}
$$
用 $\exp(-itM)/\sqrt{2\pi}$ 积分得 $Uf(t)$，则 $U$ 是收缩，且 $\Lambda\le R$ 的输入给 $t\ge-R$ 的输出。

核验标准部分的改动。先取 $C_W f=f$，使用 $4ab=M^2+k^2$ 的单位。在楔内按[02 的消去长度 (4)](../../20261211-ising-c4-02-entropy/ray/reverse.md#在楔内先消去长度)先插入 $e^{ib(R^2-\Lambda^2)}$，因相位沿正向给楔内输入。再作用 $e^{ia}e^{ib(Y^2+\Lambda^2)}$，其中 $Y=i\partial_k$。所得向量属于未来锥实空间，内部 $\Lambda$ 已消去。**此后**投影 $E$，给标准部分的实向量。固定 $b=cM,\ k=dM$ 后，质量波乘 $\sqrt M$ 是上半平面 Hardy 波的正质量半边，负半边由 $-i C_+$ 镜射给出。按同页去掉两份外窗并取 $c=1/(2R),d=0$，得到正边 $\sqrt M M^{iL}Ef(M)$、负边 $-i\sqrt M M^{iL}S f(M)$ 的整线波，其逆变换支在 $[-R,\infty)$。这里标准投影可直接施于消去长度后的向量，不要求 $E$ 与 $\Lambda$ 或 $C_W$ 交换。两侧都由 $\int M(1+M^2)^{-1}\|f(M)\|^2dM$ 支配。$C_W$ 保持长度，故实虚分解后仍得该支撑。最后按[02 的质量轴证明](../../20261211-ising-c4-02-entropy/ray/speed.md#带符号的质量轴)乘 $(\delta-iM)^{-1/2}/\sqrt2$，$\delta\downarrow0$，再同乘 $e^{-i\pi/4}$，正好得到 (3)。此证明可先在翻号偶部分使用[零质量排除](../massless/README.md)。

定义 $V f(r)=r^{iL}(Uf)(-r)$，$r>0$。于是 $V$ 从真长度变到正半轴长度，支在 $\Lambda\le R$ 的输入给支在 $r\le R$ 的输出。零长度部分自动消失。因子 $r^{iL}$ 消掉了 (3) 中几何缩放多出的质量相位，故两端通常长度伸缩交织。在 $x=\log r$ 的酉坐标取傅里叶核 $e^{-i\xi x}$，$V$ 由一个上半平面解析收缩乘子 $W(\zeta)$ 实现。可对任意两枚固定内部方向用[02 乘子证明](../../20261211-ising-c4-02-entropy/loss/symbol.md#构造)，再以可数稠密集和一致范数上盖恢复算子值版本。记 $m(\zeta)$ 为 $J_\ell\mathcal H/\sqrt A$ 在正长度上的乘子，$\mathcal H$ 为三半阶变换，则
$$
             \|m(\xi+i)\|^2=1-D(\xi)
                       =1-{\mathcal D(\xi)\over A(\xi^2+9/4)} .
   \tag{4}
$$

## 两种 Mellin 公式

从几何质量波 $M^{-1/2-i\xi}$ 到 $r^{-1/2+i\xi}$ 的乘子由 (3) 直接给出
$$
 \begin{aligned}
   B(\xi)&=a(\xi-L) E-b(\xi-L) S,\\
   a(t)&={\Gamma(1/2-it)\over2\sqrt\pi}e^{i\pi/4+\pi t/2},
   \qquad
   b(t)={\Gamma(1/2-it)\over2\sqrt\pi}e^{-i\pi/4-\pi t/2}.
 \end{aligned}                                                     \tag{5}
$$
确实核为 $e^{\pm irM}$，故指数是 $\pm i\pi(1/2-i(\xi-\lambda))/2$。用 $L$ 紧谱窗，先对质量输入的紧支光滑波在 $r$ 上作 Mellin 积分，加 $e^{-\delta r}$ 后用 Gamma 积分，去阻尼再按 Plancherel 和 $L$ 谱穷尽即可。标准部分的两端谱因子范数平方为
$$
  |a(t)|^2={1\over2(1+e^{-2\pi t})},\qquad
  |b(t)|^2={1\over2(1+e^{2\pi t})}.
$$
因此 $B$ 有界。对任一固定标准内部标签 $\eta$，
$$
                  \|W(\xi)^*\eta\|=\|B(\xi)^*\eta\|
                                  \quad\text{几乎处处 }\xi.        \tag{6}
$$
两者都是 $V$ 从输入的两种酉坐标读取，真长度零点已被 $V$ 消去。具体比较 $VV^*$ 在输出对数坐标的乘子即可。

另一方面，记
$$
       h(\zeta)=\sqrt{2/\pi}\,{\Gamma(1+s)\over 1-s}
                        \cos(\pi s/2),\qquad s=1/2+i\zeta .
$$
这是[三半阶系数](../../20261211-ising-c4-08-even-spectrum/radial.md#二次型与额外上界)，输入 $r^{-1/2+i\xi}$ 给 $h(\xi)M^{-1/2-i\xi}$。因 $Sv=-e^{-\pi L}v$，
$$
        W(\zeta)m(\zeta)
           =h(\zeta)\big(a(\zeta-L)+b(\zeta-L)e^{-\pi L}\big)v ,
                         \qquad 0<\Im\zeta\le1 .                    \tag{7}
$$
先在实轴按乘子得到，再投到任意 $L$ 紧谱窗。右边在 $0\le\Im\zeta<3/2$ 全纯，左边在开上半平面有界全纯。局部实轴的边界值唯一性给 (7)，可在有限半盘取差用有界全纯唯一性。取 $\zeta=\xi+i$，Gamma 反射式给 $|h(\zeta)|^2=1/(\xi^2+9/4)$。两项的相对相位为 $3\pi/2$，故任一谱集 $I$ 满足
$$
 \boxed{\displaystyle
  \|\mathbf1_I(L)W(\xi+i)m(\xi+i)\|^2
      ={1\over2(\xi^2+9/4)}
         \int_I\big((\xi-\lambda)^2+1/4\big)
              {1+e^{-2\pi\xi}\over1+e^{-2\pi(\xi-\lambda)}}\,
                    d\rho(\lambda).}
  \tag{8}
$$
可先取有界谱集再单调穷尽。

## 一次上盖

取 $\xi>4$，$I=[-\xi/2,\xi/2]$。令 $\eta$ 为 (8) 左侧的向量除以其范数。由 (8) 及 $\rho$ 为概率，该范数在大 $\xi$ 时趋于 $1/\sqrt2$。该 $\eta$ 的谱律被 $C\mathbf1_I\rho$ 上盖。以 $P_1(t)=1/(\pi(1+t^2))$ 表高一的 Poisson 核，由 (6) 得
$$
       \|W(\xi+i)^*\eta\|^2
             \le\int P_1(t-\xi)\|B(t)^*\eta\|^2dt .
   \tag{9}
$$
展开 (5)，两项平方和为 $1/2$，因为 $E E^*=S S^*=I$ 在标准部分。交叉项绝对值至多为
$$
        2\|\overline a(t-L)\eta\|\,\|\overline b(t-L)\eta\| .
$$
在 $t\ge 3\xi/4$ 时第二份范数按 $e^{-\pi\xi/4}$ 上盖。$t\le 3\xi/4$ 时 $P_1(t-\xi)\le C/\xi^2$，在 $t<-1$ 用第一份范数，按 $\lambda<t/2$ 和其补集分开，得可积的指数尾，因 $\rho$ 满足反射律。在 $1<t<3\xi/4$ 时用第二份范数，其平方至多为
$$
              C\left(e^{-\pi t}+\rho([t/2,\xi/2])\right).
$$
乘 $t$ 积分至多 $C(1+T(\xi/2))$，由 Cauchy 得一次积分至多 $C\sqrt{(1+T(\xi/2))\log\xi}$。因此
$$
     \|W(\xi+i)^*\eta\|^2
        \le {1\over2}
          +{C\over\xi^2}\left(1+\sqrt{(1+T(\xi/2))\log\xi}\right).
   \tag{10}
$$
而 (8) 左侧至多为 (10) 乘 $\|m(\xi+i)\|^2$。其右侧的指数比在 $I$ 上为 $1+O(e^{-\pi\xi})$。使用 (4)，乘回 $2(\xi^2+9/4)$。注意
$$
 \begin{split}
       \int_I(\xi-\lambda)^2d\rho
             &\ge \xi^2-128K_*\xi+T(\xi/2)
                         +\xi\int_{\lambda>\xi}\lambda\,d\rho-o(1).
 \end{split}
$$
确实 $\lambda>\xi/2$ 时被删去的 $\xi^2-2\xi\lambda$ 非正，$\lambda>\xi$ 时至多 $-\xi\lambda$，负侧尾仍为指数小。这证明 (1)。

## 代入三迹分支

由[完整乘子 (3)](form.md#从全轴反演)，小 $s$ 权为 $s^{-2}-(3/2)s^{-1}+O(1)$，故
$$
             {\mathcal D(\xi)\over A}
                   =128K_*\,\xi-{384K_*\over\pi}\log\xi+O(1)
                                          \qquad(\xi\to+\infty).
    \tag{11}
$$
这里 $\int_0^\infty(1-\cos x)x^{-2}dx=\pi/2$，而 $\int_0^\xi(1-\cos x)dx/x=\log\xi+O(1)$ 来自余弦尾分部。代入 (1)，用 Young 不等式吸收 $T(\xi/2)/2$ 后得 $T(R)=O(\log R)$。二幂求和得 $\int|\lambda|^{2-\epsilon}d\rho<\infty$ 对全部 $0<\epsilon<2$ 成立。故可回用[干涉项的加强](interference.md)，把 (10) 误差压到 $O(\xi^{-2})$，再代一次得到 (2)。

同样地，任何有限 $K_*$ 且 $\int |\lambda|^{1+\epsilon}d\rho<\infty$ 的分支都满足
$$
           {\mathcal D(\xi)\over A}
            \le 128 K_*|\xi| -T(|\xi|/2)
                        -|\xi|\int_{\lambda>|\xi|}\lambda\,d\rho
                                 +O(1) .
    \tag{12}
$$
因而若 $\mathcal D(\xi)/A\ge128K_*\xi-O(1)$ 沿某一正无穷序列成立，还可推出单迹波在 $L$ 的算子域中。此句保留 $1+\epsilon$ 矩的前件。若所给下盖在所有大 $\xi$ 上成立，先由 (1) 得 $T(R)=O(\log R)$ 即可自动取得此前件。
