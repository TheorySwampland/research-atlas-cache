# 只取一个有界图块也能检出大截面的慢衰减

接[截锥预解正平方 (1)–(6)](flow.md)，使用[正质量窗第 2–4 节][window]、02 [零旋转 (2)–(5)][tilt]及上游的候选前提。$X$ 固定为题定实际切线，$H=M^2$，$Q=\Lambda^2$，$w(z)=J e^{-z m^2/4}$。本页把先前的两个问题分开。先证明**每条**非固定切线都能在真质量窗中读出补偿相位。再证明[正平方稿](flow.md)的光动量叠加不会将它消掉。

## 1　结论

若 $X$ 非固定，任取两个紧段 $[a,b]\Subset(0,\infty)$ 和 $[-V,V]$，存在 $c>0$，对每个充分大的实 $T$ 有
$$
 \boxed{\begin{aligned}
   W&=\sigma_{-\frac12\log(2T)}X,\\
   \mathsf P_{W,\nu}'(sT)
        &\ge \frac{c}{T n_X(1/(2T))}
          \ \ge\ c' T^{-1-\delta_+}
                  &&(a\le s\le b,\ |\nu|\le V).
 \end{aligned}}                                                       \tag{1}
$$
下界在[正平方 (1)](flow.md)的内部只需固定的一维投影，向量的 $X$ 质量谱在一段固定正紧带内。$W$ 中对应的质量为 $T^{-1/2}$ 量级。一般非固定点这里不要求投影位于单磁列。若取[单磁稿 (2)](focus.md)给的那条反例轨道，则可同时要求单磁。

相反，每枚伸缩固定切线上，同一有界图块有
$$
        \sup_{\nu\in\mathbb R}\mathsf P_{X,\nu}'(T)
                                 \le C_X T^{-2}\qquad(T\ge1).        \tag{2}
$$
特别，$\nu=0$ 的一份预解差
$$
         \mathsf B_W(T)=\mathsf P_{W,0}(2T)-\mathsf P_{W,0}(T)
$$
始终在 $[0,1]$，不论全锥读数有限与否都有 $\sum_{j\in\mathbb Z}\mathsf B_W(2^j)\le1$。固定点上 $\mathsf B_X(T)=O(1/T)$。在任何非固定 $X$ 的 (1) 那组 $W$ 上，$\mathsf B_W(T)\ge c/n_X(1/(2T))$。这就把[大截锥的目标][old]从生成元改到一枚有界图块上。尚缺 $O(T^{-1/4})$ 的实际反向估计。

## 2　去掉一枚正截面期望的选择前提

对 $v$ 属于[正质量窗稿第 2 节][window]的测试类，设
$$
      B_v(l)=\lim_{\eta\downarrow0}
             \langle Mv,M e^{-iQ/l}w(\eta+il)\rangle,\qquad l>0.
$$
这是该稿 (1) 取 $s=l/2$ 再换相位符号。有限长度、任意质量阶的 $v$ 可用。下文允许换实结构共轭。特别
$$
           |B_v(l)|\le C_v(1+l^{-1}).                              \tag{3}
$$
对任意 $\eta>0$ 的配对有同一界。的确，将 $e^{iQ/l}$ 移到 $Hv$ 上，质量一次图只多付 $C l^{-1}\|\Lambda H v\|$。而 $w(\eta+il)$ 在质量一次图的对偶中一致有界，收敛到 $\eta=0$ 局部一致。

假设所有这些有限长度测试均恒为零。按[正质量窗稿第 3 节 (3)–(4)][window]，先在有限长度上作半平面延拓，再将局部零能式乘回负指数，在两组实热时交换消去联络。于是 $u_t=J e^{-t m^2}$ 满足
$$
             \langle u_s,Q u_t\rangle
                       =4st\langle u_s,H u_t\rangle
                                    \qquad(s,t>0).                  \tag{4}
$$
这里的 $s,t$ 对应原稿的两热时除以二。该稿在 $k_X^+(R_*)>0$ 时由此推出矛盾。现说明 (4) **逐条**已足够。

写 $h_t=J^*Q u_t$，它是普通质量二次可积函数，见[零旋转 (2)–(3)][tilt]或[高斯长度支撑][scalar]分片后多取一阶。记
$$
             d_t(m)=tm^2+\frac1{4t} e^{tm^2}h_t(m).
$$
任取 $t>0,\ z>t$。由 (4)，
$$
       \int e^{-zm^2}d_t(m)d\rho_X(m)
                      = z\int m^2 e^{-zm^2}d\rho_X(m).
$$
右边不依赖 $t$。对两个固定 $t$ 用所有足够大的 $z$，先乘一个共同的高斯成为有限测度，Laplace 唯一性便给 $d_t$ 相同。于是取 $d=d_1$，所有 $t>0$ 均有 $h_t=4t(d-tm^2)e^{-tm^2}$ 于二次范数中。这恰是[零旋转 (5)][tilt]。该稿用全自旋短长度首项令 $t\downarrow0$ 得 $d$ 为常数，随后磁谱是纯幂且 Gaussian 取等，得到整场伸缩固定。这里没有仅由一条二点纯幂选择整场。

故非固定时某个 $B_v$ 不恒零。由[正质量窗稿第 2、4 节][window]，对这一 $v$ 在 $M$ 谱两端作光滑截断 $v_j$，$Hv_j\to Hv$ 于 $M,\Lambda$ 的共同图中，$B_{v_j}$ 在 $l$ 的正紧段一致收敛。故可取单个 $v$，使 $e=Mv$ 为有固定正质量紧支撑的单位向量，且 $B_v$ 在某段模有正下界。若选[单磁稿](focus.md)的特殊 $X$，可直接取 $Hv=Jf$ 并重新归一，$f$ 光滑且有正质量紧支。此时 $B_v$ 由同一稿的实部给出。

## 3　每一枚模参数都留下信号

只在[正平方 (1)](flow.md)保留 $M$ 项投影到 $e$ 的分量。对 $r$ 在 $[a/2,b/2]$、$|\nu|\le V$、$1\le z\le2$，该分量在 $\epsilon\downarrow0$ 一致趋于
$$
         F_\nu(r,z)=\int_0^\infty b^{-1/2-i\nu}
                e^{-b/2-z^2/(2b)} B_v(r/b)\,\frac{db}{b}.           \tag{5}
$$
此处积分变量 $b$ 是光动量。每个正紧带上用 (3) 上方的定义，$\eta=\epsilon/(2b)$，$l=r/b$。两端由 (3) 和指数因子统一支配。

固定任意实 $\nu$ 及 $r>0$。若 (5) 在 $1<z<2$ 恒零，换 $x=1/(2b)$ 后是某一复密度在 $z^2$ 处的 Laplace 变换恒零。该密度乘 $e^{-x}$ 后可积，故解析延拓和唯一性给 $B_v(r/b)=0$ 于几乎每个 $b$。由连续性这与所选向量矛盾。因此
$$
        \inf_{\substack{a/2\le r\le b/2\\|\nu|\le V}}
                  \int_1^2 |F_\nu(r,z)|^2 dz>0 ,
$$
因为被取下确界的量在这个参数紧集上连续。取 $\epsilon=1/(2T), r=s/2$，代回[正平方 (1)](flow.md)得 (1)。这是利用一段外横动量的变化，证明**每一枚**固定 $\nu$ 都不会全部抵消，不是把对 $\nu$ 的正积分移到某个不受控的频带。

## 4　固定端和余量

在固定点上取维数 $1/2+\delta$。由[固定点长度表示][fixed]，$w(q)$ 在真长度 $l$ 上正比于 $q^{-\delta} l^{\delta-1/2}e^{-l^2/q}$，$\Re q>0$。在[正平方 (1)](flow.md)固定 $r=1$，取 $d=\epsilon/2$ 和 $q=(d+i)/b$。乘 $e^{-ibQ}$ 后把指数系数换成
$$
              1/q+ib=\frac{bd(1+id)}{1+d^2} .
$$
由同一高斯的质量表示，乘相位前后普通平方范数均为 $C(b/d)^\delta$，而相位后的质量平方期望除以普通平方范数为
$$
                 \frac{2\delta}{\Re((1/q+ib)^{-1})}
                                 =2\delta b d .
$$
于是[正平方 (1)](flow.md)被积向量在 $L^2(dz)$ 的范数，用 $b$ 的三角不等式，上盖为
$$
     C\int_0^\infty b^{-1/2} e^{-b/2}(b/\epsilon)^{\delta/2}
               b^{1/4}\sqrt{b\epsilon}\,\frac{db}{b}
                           \le C'\epsilon^{(1-\delta)/2}.
$$
其中 $b^{1/4}$ 来自横向 Gaussian 的二次范数，外面的 $|z|$ 项另多付 $\sqrt b$。乘上 (1) 右边的 $\epsilon/(4\pi n_X(\epsilon))$ 时先对上式平方，$n_X(\epsilon)=\epsilon^{-\delta}$，取 $\epsilon=1/T$ 得 (2)。

对 (1) 在 $T$ 到 $2T$ 积分时固定 $W$，故给出第 1 节的差额。若对每枚实际 $X$，在一列可依赖它的 $T\to\infty$ 上有
$$
          n_X(1/(2T))
          \mathsf B_{\sigma_{-\frac12\log(2T)}X}(T)\longrightarrow0,
                                                                    \tag{6}
$$
则每枚固定，仍按[消漂移][end]的候选前件回到 C。类似结论适用于任意一枚固定 $\nu$。注意[正平方 (3)](flow.md)的有限总量只对**固定的 $W$**，既不能把它直接用在 (6) 的运动轨道上，即使有不变概率求平均也仍容许 $T^{-\delta}$ 这样的可和尾。

[window]: ../../20261213-bridge-entropy/work/coneupperwave.md
[tilt]: ../../20261211-ising-c4-02-entropy/vertex/tilt.md
[old]: ../../20261213-bridge-entropy/work/rgplus.md
[scalar]: ../../20261211-conformal-locality/light/scalar.md
[fixed]: ../../20261211-conformal-locality/light/fixed.md
[end]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
