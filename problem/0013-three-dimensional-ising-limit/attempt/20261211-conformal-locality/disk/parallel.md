# 同轴截口的实空间交不能装进有限圆盘

采用[两团张量 (1)–(7)](cluster.md)的设定，另取[单磁支撑 (1)–(2)](../light/scalar.md)、07 [真实局域紧性 (1)][compact]的候选前提。本页处理同一零平面的两条切口。06 [双截锥实交 (1)][intersection]用的是交换 $u,v$ 方向的两个截锥，后者不受本页反测影响。

## 两次截断后的本质范数

记 $P_T=\mathbf1_{0<M\le T}$，$L_s=\mathbf1_{\Lambda\le s}$，$s,T>0$，内部空间不含真空。对翻号奇或翻号偶的每一部分，
$$
       \boxed{\qquad \|P_T L_s\|_{\rm ess}>0 .\qquad}                 \tag{1}
$$
进一步，在 $sT$ 足够小时有下盖
$$
 \begin{aligned}
   \|P_T L_s\|_{\rm ess,even}
         &\ \gtrsim (sT)^{1/2}
                   \big(m_X(T)/m_X(1/s)\big)^2,\\
   \|P_T L_s\|_{\rm ess,odd}
         &\ \gtrsim (sT)
                   \big(m_X(T)/m_X(1/s)\big)^3,\qquad
                 m_X(t)=\sqrt{K_X(1/t)/t} .
 \end{aligned}                                                       \tag{2}
$$
这里的两项下盖在短端都小于待证的单磁上盖量级。

证明。单磁支撑给奇空间普通算子范数
$\|P_T L_s\|\gtrsim m_X(T)/m_X(1/s)$。可取单磁质量窗 $f(sM)$，$f$ 偶、Schwartz、Fourier 支在 $[-1,1]$、$f(0)=1$，质量积分按[振子 (2)](../horizon/confined.md)的滑动幂比较。先用任意两腿翻号 $\sigma_i$。取 $\tau$ 近 $1/2$，在[张量式 (5)](cluster.md)输入两枚 $L_{s/4}$ 单位向量，再乘 $Z$ 表示的波 $s^{-1/2}\chi(Z/s)$，其中 $\chi$ 实非负、范数一、支在 $(-1/4,1/4)$。因此 $\Lambda_{12}<s/2$。在 $|r|<T/4,M_1,M_2<T/8$ 上有 $M_{12}<T/2$。横波在 $|r|<T/4$ 的范数至少 $c\sqrt{sT}$，只用 $\widehat\chi(0)\ne0$。在 $s,T$ 和其一半之间各放连续截断，按张量式 (7) 得
$$
       \|P_T L_s\|_{\rm ess,\sigma_1\sigma_2}
           \ \ge c\sqrt{sT}\prod_{i=1}^2
                       \|P_{T/8}L_{s/4}\|_{\sigma_i}.               \tag{3}
$$
从连续截断换回锐窗只需在两边各乘一个收缩。先用两份奇腿得到偶，再用一奇一偶得到奇。任意较大的 $sT$ 由单调性得 (1)。

## 两个实定位

仍用 $n\cdot d=1$ 的规范。取 $R>0$，
$$
       g(y)=-R+y^2/R,\qquad h(y)=R-y^2/R,\qquad
       V_R^\parallel=K(W_g)\cap K(W_h)' .
$$
$K$ 是真空标准实空间，撇为辛补。则无论奇偶，
$$
       \boxed{\qquad
           V_R^\parallel\not\subset K(D)
             \quad\text{对每枚有界菱形 }D .
             \qquad}                                                \tag{4}
$$
连下面的固定外波、内部长度小于 $R/4$ 的子类也不行。以 $C$ 表楔模共轭的内部实结构，在 $b,Y$ 上楔模共轭逐点作用为 $C$，质量和 $\Lambda$ 都与 $C$ 对易。这由楔反射、保持零轴的剪切、推进和剖面反射关系得到。取实 $f,\varphi\in C_c^\infty((-R/4,R/4))$ 均不恒零，$\widehat\varphi(b)=\int e^{ibv}\varphi(v)\,dv$。任意 $Cw=w,\ L_{R/4}w=w$ 有
$$
             z_w(b,Y)=ib\,\widehat\varphi(b) f(Y)w
                           \ \in V_R^\parallel .                    \tag{5}
$$
确实乘 $e^{-iH_g}$ 后在 $v$ 上的支撑为
$\operatorname{supp}\varphi+R-(Y^2+\Lambda^2)/R$，严格为正。对 $h$ 则严格为负。前者的 $b$ 解析半圈沿上半平面，后者沿下半平面，抵达 $-b$ 时都是楔模共轭；$ib$ 在零处保证平方可积，分部积分给无穷远一致可积。于是分别在右楔和左楔实空间。用 08 [剖面 (1)–(2)][profile] 平移回来即得 (5)。

若 (5) 的单位球在某一 $K(D)$，则 $e^{-tE}z_w$ 在普通范数相对紧，$E=(a+b)/\sqrt2$。扩大菱形时可取零时面重采样网，07 紧性在固定切线即可。将 $Y$ 换回 $k$，在非零外波的紧矩形 $b\in[b_0,b_1],|k|\le C$ 和 $M\le T$ 上热因子有严格正下界。投影到此矩形后除热因子，再沿固定外波收缩，得 $P_T w$ 相对紧。实结构给复化紧性，与 (1) 矛盾。

## 反向的费用

若 $L_-$ 是保持 $d$ 的零旋转生成元，规范取 $n\mapsto n+\theta e+\theta^2 d/2$，则[张量式 (3)](cluster.md)的同一求导给 $L_-/N\to \pm k_1$，按预解在 $J$ 像空间上读。$L_-$ 与总 $a$ 强对易，反方向的荷 $Q_-\ge L_-^2/a$，且该下盖与 $Q_-$ 强对易。故两腿均非真空时
$$
                  [\mathbf1_{Q_-\le o(N^2)}]J=0 .                   \tag{6}
$$
确实总 $a$ 的尾可先截掉，余下 $|k_1|$ 的窗口缩到零。式 (6) 只给平方阶下盖，没有给无界荷除以 $N^2$ 后的精确极限。

[compact]: ../../20261211-ising-c4-07-radial-comparison/massless/transfer.md
[intersection]: ../../20261211-c4-06-exterior-response/disk/intersection.md
[profile]: ../../20261211-ising-c4-08-even-spectrum/ward/profile.md
