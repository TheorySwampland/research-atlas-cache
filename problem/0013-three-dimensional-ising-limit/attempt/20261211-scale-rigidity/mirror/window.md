# 固定质量窗上的局部角速度

采用[全角 Hankel (3)][hankel]、本端[角系数费用稿](cost.md)中的时间轴比较、[能量传播][tube]以及[长对数段](long.md)所用的速度型和定向比较。取任一实际切线，磁二点可非幂。以下**不取零质量极限**，无需时间轴的上谱有限宽或 06 的有限自旋常数增长率。写 $Z=\sqrt P$，$d\rho=d\rho_X(M)$，$\theta=2\beta-1$，$l=|m|\le j$，$B_{j,m}=1/((2j+1)((j-l)!(j+l)!)^2)$。

## 真正质量窗上的秩

<!-- dag
id: mirror-mass-window
claim: 不需要时间轴宽或二点幂，按任一非零有界质量段上的单磁平方可积窗，取 Casimir 秩 j 及角 m 上的首项系数。在固定对数段，真实谱量归一的角移平方误差及速度亏损为 O(log(j+1)/j + m²/j²)。非负归一质量窗可随 j 改变，只多付质量平方根上端与窗二次范数正对数除以 j。不能据此交换次数发散和取零质量两种极限。
use: [mirror-angular-cost, mirror-long-speed, ../../20261211-ising-c4-02-entropy/front/hankel.md, ../traceprobe/tube.md]
-->

在共同有限带 $v$ 的单磁投影中，第 $m$ 行写成 $p_{\operatorname{sgn}m}^l F_m(M,E)$，零次前因子为一。令 $w\ne0$ 属于 $L^2(d\rho)$，支在 $0<M\le B$，$B<\infty$。令
$$
   c_{j,m}^{w}(v)=
         \int \overline{w(M)}\,
                    [E^{j-l}] (\mathcal P_j^{ll}F_m)(M,E)\,d\rho(M).
                                                                    \tag{1}
$$
$\mathcal P_j^{ll}$ 是对变量 $u=E/M\in[-1,1]$，以 $(1-u^2)^l$ 作权，取第 $j-l$ 个 Jacobi 正交层，再写回 $E$。读数在任一固定共同带连续。令 $C^w_{j,m}(r)$ 为 $Z\le r$ 上的 Riesz 向量，$N^w_{j,m}(r)$ 为其平方范数。

同[长段稿](long.md#实际累积谱量作归一)，$t=\log Z$，在任一固定 $I=(s,s+T]$ 上用
$$
      u_m=\frac{\mathbf1_I(\log Z)}{\sqrt{4j\,N^w_{j,m}(Z)}}\,
                                        C^w_{j,m}(e^{s+T}) .
$$
对 $j$ 充分大、$-j\le m<j$，有
$$
  \boxed{\quad
     \|D_+u_m-u_{m+1}\|^2+\langle u_m,(1-|D|^2)u_m\rangle
           \le C_{I,w}\left(\frac{\log(j+1)}j+\frac{m^2}{j^2}\right).
          \quad}                                                     \tag{2}
$$
同样有倒向式和能量速度偏差 $1-4V_0$ 的同阶上盖。若 $|m|=o(j)$，$\|u_m\|^2\to T$。对随 $j$ 改变的 $w\ge0,\ \int w\,d\rho=1$，右边可改成
$$
           C_I\left(
               \frac{\log(j+1)+\sqrt B+\log^+\|w\|_2}{j}
                                    +\frac{m^2}{j^2}\right).        \tag{3}
$$
两行必须用同一枚 $w$。例如取 $\epsilon_j=e^{-o(j)}\downarrow0$，$w_j=\mathbf1_{0<M\le\epsilon_j}/\rho((0,\epsilon_j])$，则由滑动幂二次范数正对数为 $o(j)$。但该例没有控制 (1) 对[零质量方向系数](casimir.md)随 $j$ 一致的逼近。

## 逐质量的变换与上盖

在 $0<r\le R$ 上，(1) 中的系数由[费用稿 (3)](cost.md#casimir-筛阶不损失指数)的同一计算有
$$
     N^w_{j,m}(r)\le C_R e^{C_R\sqrt B}
                  \|w\|_2^2 B_{j,m} r^{4j}.                         \tag{4}
$$
此处只取单磁列，Hankel 变量积分到 $r^2$。$h^j$ 的二次范数给 $r^{2j+1}/\sqrt{2j+1}$，其余指数至多 $e^{2r\sqrt{2M}}$。

对每一物理质量，(1) 在积分前的 $2j+1$ 个系数按[零质量稿 (6)](casimir.md#lorentz-作用)变换。说明这里保留整个 Jacobi 首项的必要性。先取有限普通角，逐质量把各 $F_m$ 展开成关于 $E$ 的多项式列，在任一复紧集上一致。令
$$
       E=M u,\qquad p_\pm=iM\sqrt{1-u^2}\,e^{\pm i\phi},
                       \qquad -1\le u\le1 .
$$
在此二球面上，取 $j$ 次球谐投影，正是逐行用 $\mathcal P_j^{ll}$。因为第 $m$ 行先取出 $(1-u^2)^{l/2}e^{im\phi}$，余下正交权就是 $(1-u^2)^l$。球谐投影对三动量多项式的实现为按三维二次型取调和分解，故与复正交群相容。实 Lorentz 变换在此坐标中就是复正交变换。得到的第 $j$ 次球谐唯一来自 $j$ 次齐次调和多项式。将该多项式限制到 $(E,\mathbf p)=(1,\cos\phi,\sin\phi)$，每行仅留最高次系数，正是 (1) 的被积系数。具体地，球面上次数小于 $j$ 的差额用 $E^2-|\mathbf p|^2=M^2$ 齐次化，限制到零向时这些项全消去。该做法没有把球面本身直接搬进实质量壳。

先在实壳取 Lorentz 变换再作整延拓，和先对各多项式作复正交变换再取球面投影相同。逐项在 $p_+p_-=E^2-M^2$ 下化简即可，所需复紧集上 Taylor 一致收敛。于是上段的多项式等式传到有限普通角的整函数。再用 (4) 及共同谱带的 Lorentz 放大界，撤去普通角截断。对 $\rho$ 积分保持变换式，故[相邻行的精确配对 (5)](shift.md#反厄米性给出的精确配对)和[长段端点上盖 (2)](long.md#端点与余量)对本页的各 $N^w$ 仍成立。在零端 $N^w\to0$ 由 (4) 给出，$j\ge1$。实际只在 $N^w$ 有正下界的区间使用含分母的式子。

## 单磁探针与下盖

令 $r$ 限于一枚固定正紧段。用[单位带比较波](cost.md#单磁比较带给下盖)，将 $h$ 窗按长度 $r^2$ 换元保持 $L^2$ 范数一，记为 $f_{j,r}$，非负，支在
$$
       1-\frac1{2(j+1)}< h/r^2 <1-\frac1{4(j+1)} .
$$
所得
$$
       v=p_{\operatorname{sgn}m}^{\,l}F(E),\quad
       F(E)=E^{-l}\int J_{2l}(2\sqrt{hE}) f_{j,r}(h)\,dh
$$
在 $Z\le r$，且 $\|v\|\le C_I (j+1)^\theta$。用 Rodrigues 公式在 $E=Mu$ 取 $F^{(j-l)}(Mu)/(j-l)!$ 的 $(1-u^2)^j$ 归一平均。奇次全消去，按 $M$ 展开有
$$
  c_{j,m}^{w}(v)=\frac{(-1)^{j-l}}{(j-l)!}
       \sum_{q\ge0}
          \frac{\mu_{2q}\, b_{j,q}}
                         {(2q)!(j+l+2q)!}
              \int h^{j+2q} f_{j,r}(h)\,dh ,
                                                                    \tag{5}
$$
其中
$$
   \mu_{2q}=\int \overline w M^{2q}\,d\rho,\qquad
   b_{j,q}=\frac{\int_{-1}^1 u^{2q}(1-u^2)^jdu}
                 {\int_{-1}^1 (1-u^2)^jdu}
             =\frac{(1/2)_q}{(j+3/2)_q}.
$$
对非负归一窗只留 $q=0$ 即得
$$
         N_{j,m}^{w}(r)\ge c_I (j+1)^{-2\theta}
                                               B_{j,m} r^{4j}.      \tag{6}
$$
对固定非零复窗，存在首个 $q_0$ 使 $\mu_{2q_0}\ne0$，因为 $M^2$ 的多项式在有界正质量段稠密。该项给 (6) 另乘 $c_{I,w}(j+1)^{-6q_0}$ 的下盖。确实 $b_{j,q_0}\asymp_{q_0}(j+1)^{-q_0}$，阶乘比贡献 $(j+1)^{-2q_0}$，积分中 $h$ 在固定正紧段。其余各项与首项的绝对值之比总和为 $O_{I,w}(j^{-2})$，用 $b_{j,q}\le b_{j,q_0}$、每增加一阶的阶乘比至多 $(j+1)^{-2}$ 及质量有界即可。以上估计对所有 $|m|\le j$ 一致。

将 (4)、(6) 及复窗的修改代入[长段稿 (2)](long.md#端点与余量)，便得 (2)–(3)。范数下盖同该稿，用相邻行 Cauchy 与各自上盖。整个推导不依赖真实静止自旋投影与真实长度投影对易。

[hankel]: ../../20261211-ising-c4-02-entropy/front/hankel.md
[tube]: ../traceprobe/tube.md
