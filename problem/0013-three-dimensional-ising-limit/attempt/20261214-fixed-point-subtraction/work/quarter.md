# 真薄窗的四分之一次检验

本篇用[按角序的热间隔 (2)–(5)](fan.md)及[正部迹 (1)–(3)](positive.md)加强[真薄窗下盖 (1)、(6)、(7)](rate.md)。采用这些推导和[磁薄窗 (1)–(2)](packet.md)的全部候选前件。记 $\alpha=1/2+\delta_-$，$\beta=1/2+\delta_+$，仍固定题定实际切线和原菱形网。

## 1　结论

令 $h=\sqrt\epsilon$。把[下盖稿](rate.md)的两端开窗、中盘、半径段 $I$、条件量 $d_\epsilon=d_\epsilon(r;\lambda,L)$ 以及实磁体窗 $\xi_{\lambda,\epsilon}$ 全部保持不动。令
$$
     b=1+2\beta<5/2,\qquad
      n_X(\epsilon)=h K_X(h).
$$
在全部实际切线上，$0<d_\epsilon<1/4$ 时有
$$
 \boxed{\qquad
       \mathcal E_{\lambda,L}(\xi_{\lambda,\epsilon};r)
         \le C\,\lambda^{-1} n_X(\epsilon)
                       d_\epsilon\log^b(e/d_\epsilon).
        \qquad}                                                      \tag{1}
$$
这里 $\mathcal E$ 是[磁薄窗 (2)](packet.md)的正预解二阶差。$d_\epsilon=0$ 时右侧读零。没有假定整枚实时间磁窗有次高斯尾。常数不需依赖 $X$，只要 $\epsilon$ 充分小，可依赖 $I$ 和固定的光滑测试。

若 $X$ 不固定，按[下盖稿 (5)–(6)](rate.md)选弧长和第二窗截止，在一组正测度的 $r$ 上对所有充分小 $\epsilon$ 即得
$$
 \boxed{\qquad
    d_\epsilon(r;\lambda,L)\ \ge\
       \frac{c\lambda}{n_X(\epsilon)\log^b(e/\epsilon)}
          \ \ge\ \frac{c'\lambda\,\epsilon^{\delta_+}}
                              {\log^b(e/\epsilon)} .
        \qquad}                                                      \tag{2}
$$
这里 $\delta_+<1/4$。量词仍是每个非退化半径段、每个充分小而固定的 $\lambda$，以及依赖 $\lambda$ 的每个充分大有限整数 $L$。$c,c'$ 和测度下界不需依赖所选小角宽。厚度阈值允许依赖角宽和截止。

## 2　切成推进系里的普通面窗

用[磁薄窗 (1)](packet.md)的坐标
$$
        (t,\rho n)=(r\sigma,r(1+\sigma+\epsilon z)n(\theta)).
$$
把角变量以步长 $h$ 作光滑单位分解，每个支撑满足 $|\theta-ih|\le 2h$。指标位于长 $N\asymp\lambda/h$ 的整数段内。下文 $h$ 充分小，保证 $Nh<1/4$。以共同整数 $J$ 作模，把支撑分成 $J$ 类，同类指标至少差 $J$。$J$ 按[角序高矩稿 (1)](fan.md)选定。

把时间原点移到下锥顶。变换到高矩稿的 $e_i$ 静止系后，体窗第 $i$ 片的时空支撑都在直径 $C h$ 的盒内。原来的体积密度绝对值至多
$$
          \frac{C}{\lambda\epsilon}\le\frac{C'}{N h^3}
$$
因为柱坐标雅可比为 $r^2\epsilon\rho$，且 $r,\rho$ 在正紧段。变换不改这个上盖。把该系的时间写为 $h\tau_i$，$|\tau_i|\le C$。因此其真空波可写为
$$
                \frac1N\int_{-C}^{C} A_i(\tau_i)\Omega\,d\tau_i ,
                                                                    \tag{3}
$$
其中 $A_i(\tau_i)$ 为该平面的一枚实磁窗，面积密度至多 $C'h^{-2}$，支持满足高矩稿 (1)。这个等式用[面磁能量界 (3)–(5)][energy]及标量场 Lorentz 协变。各 $\tau_i$ 不必相同。每个片的全部实支撑仍严格在第一开窗内，厚度固定时可给出正余量。

固定一类 $U$，先以**同一个** $\tau\in[-C,C]$ 拼
$$
              A_U(\tau)=N^{-1}\sum_{i\in U}A_i(\tau).
$$
这里各平面的时钟方向并不相同。类内都严格类空，谱和自伴。$\xi_{\lambda,\epsilon}$ 是将 $A_U(\tau)\Omega$ 在 $\tau$ 上积分再对有限类求和的向量。高矩稿 (2) 给
$$
 \omega(|A_U(\tau)|^m)^{1/m}
       \le C m^{1/2+\beta}
            \left(\frac{g_X(h)^2}{N}\right)^{1/2}
       \le C' m^{1/2+\beta}
            \left(\frac{n_X(\epsilon)}{\lambda}\right)^{1/2},
               \qquad g_X(h)^2=K_X(h).
$$
这是对一类中的**整排**做矩估计。把各个推进系单独取绝对值再加会多出 $\sqrt N$ 的量级。直接用原静止系的单面估计则留下 $n_X(\epsilon^2)$。

## 3　保留整枚条件盘

对固定的 $U,\tau$，每枚片都能在自己的平面上取开邻域，仍有正余量并保持类内分离，允许随厚度改变。可只在支撑的紧邻域放有限并的开矩形。各片有[平面补缝及矩阵逼近][mesh]，整体作 Lorentz 搬运。不同片的因子对易，有限个因子的乘积仍给内部含单位的矩阵逼近。实际使用的第一端因而容许[正部迹 (3)](positive.md)。第二端按[贴锥窗第 5 节](mantle.md)取分片平面，逼近到中盘与第二端的并能覆盖 $N_{\lambda,L}(r)$ 中任给的内紧菱形。第一端始终属于原开窗，第二端也不出原厚度。条件盘不收缩。

由[磁薄窗第 3 节](packet.md)同一正序、Fatou 和完整条件差比较，(1) 右侧已上盖每个 $A_U(\tau)\Omega$ 的二阶差，因信息量可统一用 $d_\epsilon$ 选取截断。对 $\sqrt{\mathcal E}$ 用三角不等式，(3) 的积分区间和类数均固定，得到 (1)。取[下盖稿 (6)](rate.md)的正下界，再按该稿第 3 节末的标量反解，用 $b$ 代替三即得 (2)。

## 4　足够的上界

由此，将[下盖稿 (7)](rate.md)放宽为在其半径及轮廓范围上
$$
  \liminf_{\epsilon\downarrow0}
           n_X(\epsilon)\log^b(e/\epsilon)
                       d_\epsilon(r;\lambda,L)=0 .                 \tag{4}
$$
特别沿序列 $d_\epsilon=O(\epsilon^{1/4})$ 足够。甚至若对每枚实际切线、每个所需的离散 $\lambda,L$，有
$$
        \liminf_{\epsilon\downarrow0}
             \epsilon^{-1/4}\int_I
                      \min(1,d_\epsilon(r;\lambda,L))\,dr<\infty,   \tag{5}
$$
也足够，因 (2) 在一份共同正测度集上成立。若不使用条件信息的可测性，可按上积分读 (5)。切线和角宽之间不要求同一序列。证明所有切线固定后仍用[原格消漂移][end]等候选回到完整 C。

固定端有有限平面代价时已有[正厚度 (2)](thickness.md)的 $o(\sqrt\epsilon)$。在一般切线上 (1) 只把上界所需幂次从二分之一降到四分之一。**没有**证明一般切线的 (4) 或 (5)。[截锥参数 $T$ 的旧四分之一次条件][old]针对沿尺度运动的场。本篇的 $\epsilon$ 是同一枚场上两枚真实时空开窗的法向厚度，二者不能按 $T=1/\epsilon$ 直接互换。

[energy]: ../../20261211-ising-kac-fold/modular/energy.md
[mesh]: ../../20261211-ising-c4-02-entropy/seam/slice.md
[end]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
[old]: ../../20261213-bridge-entropy/work/rgplus.md
