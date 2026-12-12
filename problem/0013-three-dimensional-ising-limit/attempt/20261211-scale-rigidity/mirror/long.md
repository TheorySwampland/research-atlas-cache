# 不预设时间轴宽的长对数段速度

取[零质量系数 (1)–(6)](casimir.md)中的任一实际切线，采用该稿、02 [速度 (1)–(4)][velocity]、12 [定向比较 (1)–(2)][compare]的候选前提。无时间轴有限宽、二点幂或伸缩平均的假设。$t=\log Z$，$Z=\sqrt P$，$P$ 为二次光荷的共同谱上界，去真空。$D=(D_1,D_2)$，$V_0,\mathbf V$ 与 $Z$ 强对易，$D_+=D_1+iD_2$ 把 $e^{im\phi}$ 行送至 $e^{i(m+1)\phi}$ 行。

## 实际累积谱量作归一

<!-- dag
id: mirror-long-speed
claim: 任一实际切线，无时间轴宽与齐次假设。按每行真实 Riesz 累积量作谱归一，长对数段上的相邻角移平方误差、推进和能量速度偏差的平均，上极限至多为常数乘 1/j+m²/j²，先固定总次数 j 和角行 m 再让段长趋无穷，段起点任意。额外有端点精确比值上盖。
use: [mirror-casimir-boost, ../../20261211-ising-c4-02-entropy/front/velocity.md, ../../20261212-ising-12-scale-flow/combination.md#定向比较]
-->

固定总次数 $j\ge1$，省略 $j$，记 $C_m(r)=C_{j,m}^X(r)$，$N_m(r)=\|C_m(r)\|^2$。对 $I=(s,s+T]$，$T>0$，置
$$
    u_m(I)=\frac{\mathbf1_I(\log Z)}
                 {\sqrt{4j\,N_m(Z)}}\, C_m(e^{s+T}),\qquad |m|\le j .
$$
$N_m$ 用右连续累积量，在每个正紧段有严格正下界。只在 $I$ 内取商。对 $-j\le m<j$ 令
$$
 \begin{aligned}
    L_{j,m}(I)&=\|D_+u_m-u_{m+1}\|^2+
                        \langle u_m,(1-|D|^2)u_m\rangle ,\\
    b_{j,m}&=\sqrt{(j-m)(j+m+1)}/j .
 \end{aligned}
$$
倒向 $D_+^*$ 作用在 $u_{m+1}$ 并把第二项换到 $u_{m+1}$，得到同一个 $L_{j,m}$。绝对常数可取为下式第一行给出的值，
$$
 \boxed{\begin{aligned}
    \limsup_{T\to\infty}\ \sup_{X,s}
            \frac{L_{j,m}((s,s+T])}{T}
      &\le 2(1+\beta/j-b_{j,m})\\
      &\le \frac{2\beta-1}{j}
                      +C\,\frac{1+m^2}{j^2}.
 \end{aligned}}                                                     \tag{1}
$$
$\beta<3/4$ 是磁滑动上幂。固定 $m$ 再送 $j\to\infty$，有 $\|u_m\|^2/T$ 一致趋一，仍先取无限长段的上下极限。由 12 [比较 (1)][compare]，以 $1-|D|^2$ 的常数倍上盖
$1-4V_0,\ |D-4\mathbf V|,\ 4\sqrt{V_0^2-|\mathbf V|^2}$，故这些偏差有同阶的平均上盖。并未得到任一固定低阶上速度取等。

## 端点与余量

由[零质量系数 (6)](casimir.md)所接的[相邻行配对 (5)](shift.md#反厄米性给出的精确配对)，有
$$
 \begin{aligned}
   \langle u_{m+1},D_+u_m\rangle
      &=\frac{1}{2j}\int_I
          \left(\frac{j-m}{R(t)}+(j+m+1)R(t)\right)dt,\\
      R(t)&=\sqrt{\frac{N_{m+1}(e^t)}{N_m(e^t)}} .
 \end{aligned}
$$
右侧恰为
$$
       b_{j,m} T+\frac1{2j}\int_I
       \left(\sqrt{\frac{j-m}{R(t)}}-\sqrt{(j+m+1)R(t)}\right)^2dt .
$$
另一方面，
$$
        \|u_m\|^2=\frac1{4j}\int_I
                    \frac{dN_m(e^t)}{N_m(e^t)}
          \le \frac1{4j}\log\frac{N_m(e^{s+T})}{N_m(e^s)} .
$$
在连续部分为等式，正跳点用 $(x-y)/x\le\log(x/y)$ 于 $x\ge y>0$。所以在**任意长度**的区间都有
$$
 \boxed{\begin{aligned}
      L_{j,m}(I)+\frac1j\int_I\left(
        \sqrt{\frac{j-m}{R(t)}}-\sqrt{(j+m+1)R(t)}
                                                  \right)^2dt
       &\le\frac1{4j}\log
              \frac{N_m(e^{s+T})N_{m+1}(e^{s+T})}
                   {N_m(e^s)N_{m+1}(e^s)}
                -2b_{j,m}T .
 \end{aligned}}                                                      \tag{2}
$$
特别两个累积量之积除 $r^{8\sqrt{(j-m)(j+m+1)}}$ 非降。每行还由[零质量系数 (2)](casimir.md)有
$$
       \log\frac{N_m(e^{s+T})}{N_m(e^s)}
                        \le (4j+4\beta)T+C_j .                      \tag{3}
$$
这里 $C_j$ 仅要求每个固定 $j$ 有限。将它用于 (2)，先固定 $j$ 再送 $T\to\infty$。因为 $b_{j,m}^2=1+j^{-1}-m(m+1)j^{-2}$，即得 (1)。同时 $\limsup_T\sup_{X,s}\|u_m\|^2/T\le1+\beta/j$，而 $\|u_m\|\|u_{m+1}\|\ge b_{j,m}T$，给所称范数下盖。

## 固定段的缺口

写
$$
         a_{j,m}(X)=N_{j,m}^X(1).
$$
按[系数换单位 (5)](casimir.md)，(3) 的左端精确为
$$
   4jT+\log\frac{K_X(e^{2s})}{K_X(e^{2(s+T)})}
    +\log\frac{a_{j,m}(X_{[e^{2(s+T)}]})}
                    {a_{j,m}(X_{[e^{2s}]})}.
$$
因此对每个固定 $m$，最后一项的正部若是 $o(j)$，就可在相应的固定段取得 (1) 的零极限。只需相邻两行之积的同样控制。这个局部条件没有由 (3) 自动得到。另一个充分条件是[逐门槛有限宽](ladder.md)，其下[各行范数 (1)](mode.md)已经给出更强的多项式控制和[固定窗速度](shift.md)。

[velocity]: ../../20261211-ising-c4-02-entropy/front/velocity.md
[compare]: ../../20261212-ising-12-scale-flow/combination.md
