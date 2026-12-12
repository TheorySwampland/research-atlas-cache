# 投到差路径后的两个速度和两段费用

沿用[正鞅](../martingale.md)、[差路径漂移](../drift.md)及[即时速度比](ratio.md)。下面的两个过程在任何终时选取之前就已确定。它们给出的重叠下盖分别向即时速度收取从零到 $3T/4$ 的费用，向平均速度只收取最后 $[T/2,T]$ 一段。两段的费用目前都没有统一上盖。

## 两种投影

令 $\mathcal D_t$ 为到 $t$ 的整份差路径，$D_t=A_t-B_t$ 未除以 $t$。写 $m=m^X(A_t)-m^Y(B_t)$，$\bar m=E[m\mid\mathcal D_t]$。原差路径律下
$$
                      dW=(dD-\bar m\,dt)/\sqrt2
$$
是 $\mathcal D_t$ 布朗创新。每个正权位置 $i$ 和每层 $j=X,Y$ 定义
$$
 M_i^j(t)=\frac{w_i}{h_j}E[U^j_{t,i}\mid\mathcal D_t],\qquad
 V_i^j(t)=\frac{w_i}{t h_j}E[H^j_{t,i}\mid\mathcal D_t],
 \qquad z_i^j=M_i^j/V_i^j.
$$
初值 $M_i^j(0)=V_i^j(0)=\pi_i^j=w_i c_i^j(0)/h_j$。两份 $M$ 是正鞅，两份 $V$ 有如下额外随机项，
$$
 \boxed{\quad
         dM=M a\cdot dW,\qquad
         dV=(M-V)\frac{dt}{t}+V b\cdot dW .
 \quad}                                                             \tag{1}
$$
省略指标时取同一位置同一层。令 $\varepsilon_X=1,\varepsilon_Y=-1$，$\Gamma_i^j$ 为[漂移稿 (3)](../drift.md)中的 $G_{i,t}^j$。则
$$
     a_i^j=
     \frac{E[U^j_{t,i}(m-\bar m)+\varepsilon_j\Gamma_i^j\mid\mathcal D_t]}
          {\sqrt2 E[U^j_{t,i}\mid\mathcal D_t]},\qquad
     b_i^j=
     \frac{E[H^j_{t,i}(m-\bar m)\mid\mathcal D_t]}
          {\sqrt2 E[H^j_{t,i}\mid\mathcal D_t]} .
$$
这也可直接由[漂移稿 (1)、(5)](../drift.md)推出。对任何固定 $L>t$，$tV+(L-t)M$ 为投到差路径后的鞅，未除以 $L$。由该稿给出的漂移，密度鞅相对标准布朗创新的系数为 $tV b+(L-t)M a$。取两个不同的 $L$ 相减得第一式，再代回得第二式。所有 $a,b$ 在固定表上有确定界，由分数系数界及有限信号直接得到。

单层速度比的熵恒等式在投影后为
$$
 \begin{aligned}
 E\!\left[-\log\frac{V(T)}{V(0)}\right]
      &=E z(T)-1+\int_0^T E(z-1)^2\,\frac{dt}{t}\\
      &\quad+\tfrac12\int_0^T E\left[
          |b+z(a-b)|^2-|z(a-b)|^2\right]dt .
 \end{aligned}                                                       \tag{2}
$$
这是因
$$
      dz=z(1-z)\frac{dt}{t}+z(a-b)\cdot(dW-b\,dt).
$$
对 $\log V$ 作 Itô 展开后代入 $dEz$ 即得。有限时间上原 $U$ 与其倒数、$H/t$ 与其倒数均有各固定阶矩一致上盖，见[速度比稿](ratio.md)。条件 Jensen 使 (1) 中的量满足同样界，允许先从正时间积分再到零。$E(z-1)^2/t$ 的可积性也可由上述微分式移项得到。式 (2) 的最后一项来自条件化，不能在[速度比稿 (1)](ratio.md)里仅将两个过程替换为条件均值。

## 亲和度的收支

定义
$$
     G(t)=E\sum_i\sqrt{M_i^X M_i^Y},\qquad
     F(t)=E\sum_i\sqrt{V_i^X V_i^Y},\qquad
     F(0)=G(0)=Z_0 .
$$
令 $E_{G,t},E_{F,t}$ 分别表示在位置和原差路径上乘上述平方根并按总质量归一后的期望。记 $\Delta a_i=a_i^X-a_i^Y$，$b$ 同样。定义
$$
       \alpha(t)=\tfrac18 E_{G,t}\|\Delta a_i\|^2,\quad
       \beta(t)=\tfrac18 E_{F,t}\|\Delta b_i\|^2,\quad
       q(t)=\tfrac12 E_{F,t}\big(\sqrt{z_i^X}-\sqrt{z_i^Y}\big)^2 .
$$
有精确等式
$$
 \boxed{\quad
   G'=-\alpha G,\qquad
                (t F)'=G+F q-t F\beta .
 \quad}                                                             \tag{3}
$$
事实上对两个投影密度的几何平均作 Itô 微分，二次变差项分别为 $\alpha,\beta$ 所计的损失。第二式的一次项为
$$
      \tfrac12 E\sum_i\sqrt{V_i^X V_i^Y}\,(z_i^X+z_i^Y)
                    =G+F q .
$$
用积分因子解 (3) 得
$$
 \frac{F(T)}{Z_0}
   =\frac1T\int_0^T \exp\left(-\int_0^s\alpha-\int_s^T\beta\right)ds
   +\frac1{T Z_0}\int_0^T F(s)q(s)\exp\left(-\int_s^T\beta\right)ds .
 \tag{4}
$$
第二项恒非负。取第一项中的任一段 $aT\le s\le bT$，$0<a<b<1$，有
$$
   -\log\frac{F(T)}{Z_0}
             \le-\log(b-a)+\int_0^{bT}\alpha(s)\,ds
                                      +\int_{aT}^T\beta(s)\,ds .
 \tag{5}
$$
与[固定终时控制](../drift.md)相比，$\alpha,\beta$ 都不含未来时刻，$\beta$ 只用一个固定倍率段。特别地 $\beta$ 只计条件协方差的方向，未计 $U$ 的直接鞅系数。

## 跨倍率历史

取[正鞅稿 (7)](../martingale.md)的终时、信号单位及两个外站。这里的 $F(T)$ 就是[漂移稿 (6)](../drift.md)的整条差路径亲和度。以 $H_\epsilon(R,k)$ 表[弱键稿](../contact.md)的失配历史长度。由该上盖及 (5)，
$$
        \int_0^{3T/4}\alpha(s)\,ds+\int_{T/2}^T\beta(s)\,ds
               \ge c_\epsilon H_\epsilon(R,k)-C_\epsilon .
 \tag{6}
$$
因此若对 $k=2,3$ 分别在一条无界列上得到两段费用和的统一上盖，进而在某条无界列上得到关于 $k\to\infty$ 的上极限为 $o(\log R)$，便足以推出 C。也可直接在 (4) 保留速度比不一致给出的正项。尚未得到这些实际估计。
