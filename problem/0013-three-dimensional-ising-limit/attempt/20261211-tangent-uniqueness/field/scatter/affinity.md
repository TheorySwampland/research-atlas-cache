# 全谱平方 Hellinger 距离的精确首项

固定两枚实际切线 $X,Y$ 与共同体窗 $f,g$，采用[局部反演 (1)–(6)][inverse]及[路径上盖 (2)–(10)][variation]的候选前提。对每条切线 $Z$，记
$$
       \tau_Z=\sqrt{K_Z(R)},\qquad
       dP_{Z,R}(u)=\frac{d\rho_{Z;f,g_R}(u)}{(1+u)^3},\qquad
       dP_0(u)=\frac{(A+uB)\,du}{(1+u)^3},
             \qquad A=\int f,\quad B=\int g .
$$
对有限正测度定义
$$
       H^2(P,Q)=\int(\sqrt{dP/d\nu}-\sqrt{dQ/d\nu})^2\,d\nu
$$
其中 $\nu$ 取任一共同支配测度。没有除以二，也没有先将 $P,Q$ 各自归一。

## 结论

沿任一 $R\to\infty$ 取 $\delta\downarrow0$ 使 $\tau_Z/\delta\to r_Z$ 有限，$Z=X,Y$。定义
$$
   B_{Z,c}(s)=A+cB+\sum_{\beta_{Z,j}=c\alpha_{Z,i}}
              (a_{Z,i}+c b_{Z,j}) F_{r_Z d_{Z,ij}}(s),\qquad
   d_{Z,ij}=\beta_{Z,j}\sqrt{c a_{Z,i}b_{Z,j}} ,
$$
$F$ 如[局部反演][inverse]。则
$$
 \boxed{\quad
       \lim_{R\to\infty}\frac{H^2(P_{X,R},P_{Y,R})}{\delta}
            =\sum_{c>0}\frac1{(1+c)^3}\int_{\mathbb R}
                    \big(\sqrt{B_{X,c}(s)}-\sqrt{B_{Y,c}(s)}\big)^2ds .
       \quad}                                                        \tag{1}
$$
右侧只和两场的可数根比集，级数有限。也可将 $P_{Y,R}$ 换为 $P_0$，此时 $B_{Y,c}=A+cB$。与[全谱变差的一份对数][variation]相比，此处完全保留精确首项。

特别取 $\delta=\sqrt{K_X(R)+K_Y(R)}$。若 $X,Y$ 是固定探针方差一且不同的两枚实际切线，对[根比分离 (4)][resonance]的同一对窗有
$$
        \boxed{\qquad
            H^2(P_{X,R},P_{Y,R})\asymp_{X,Y,f,g}\delta .
               \qquad}                                               \tag{2}
$$
上盖对任意固定窗成立。下盖若失败可沿反例子列取 $r_X,r_Y$，其中一个至少为 $1/\sqrt2$。取该场专有的第一根比，(1) 相应项严格正，由[区间平均 (7)][inverse]即可。这仍是 C 失效时的必然后果，没有建立跨格控制。

## 按两种标量质量的较小者计费

以下只比较一枚 $Z$ 和独立版本，略去下标。用[二维坐标 (2)–(6)][chart]的正角片。平方 Hellinger 距离在同一可测推前下不增，可由条件 Cauchy 得到。对成对相加的正测度，
$$
             H^2(\sum_j P_j,\sum_j Q_j)\le\sum_j H^2(P_j,Q_j)
$$
是同一性质作用于不交并。另有 $H^2(P,Q)\le\int |dP-dQ|$。

令 $\eta=\eta_1+\eta_2+\eta_\times$ 为[坐标稿 (3)][chart]平方展开所得各项，分解按各片自己的 $\lambda,\mu$ 选择。由同一点上的 $|d\eta_\times|\le 2\sqrt{d\eta_1 d\eta_2}$，
$$
       \big(\sqrt{d\eta}-\sqrt{d(\eta_1+\eta_2)}\big)^2
                                 \le4\min(d\eta_1,d\eta_2).          \tag{3}
$$
这些不等式都按共同支配密度理解。取[路径稿 (3)][variation]的第一坐标洞 $H$。在 $H$ 内以第二份质量 $\eta_2$ 支付，由[坐标稿 (4)][chart]至多 $C\ell$。在 $I\setminus H$ 以 $\eta_1$ 支付。固定第一坐标 $t$，由[坐标稿 (3)][chart]及算子 $S(t)$ 的正交谱，
$$
          \frac{d(\operatorname{pr}_1)_*\eta_1}{dt}
                 \le2\|v_1\|^2\|R(e^{it})U_{12}\|^2 .
$$
只积第二坐标属于 $I$ 的部分也成立。按[路径稿 (4)][variation]及其后的平方积分，洞外仍至多 $C\ell$。$\ell$ 较大时由两边际上盖直接支付。故 (3) 在任一整片上的费用至多 $C\min(1,\ell)$。这一步使用了平方，避免一次导数的绝对积分。

把带权角片推前到比值，先以 (3) 丢掉交叉项，再以[路径稿 (8)][variation]的变差处理两个平方项。用 $H$ 的三角不等式，得到逐片
$$
  H^2(P_{\lambda,\mu},P^0_{\lambda,\mu})
      \le C p_{\lambda,\mu}\min\!\left\{1,\
            \tau\sqrt n + n\tau^2 L_m+\tau L_m\right\},
  \quad
  L_m=1+\log^+(1/m),\qquad m=\min(\lambda,\mu) .                      \tag{4}
$$
这里 $p_{\lambda,\mu}=\lambda(\lambda/\mu)/(1+\lambda/\mu)^3$，$n\le C(1+m^{-4/3})$。所用[酉块 (10)][variation]的导数积分对全部正剂量成立。若 $\epsilon=C\tau^2 L_m$ 太大不能用引理，则 (4) 由片总质量直接得到。关键是
$$
    \min(1,n\tau^2 L_m)\le\tau\sqrt{n L_m},\qquad
    \sum_{\lambda,\mu}p_{\lambda,\mu}(1+m^{-2/3})L_m<\infty         \tag{5}
$$
其中和仅限 $m\le C_{f,g}$，其余片无根。第二式由固定 $m$ 的 $p$ 和为 $O(m)$ 及按二幂求和。于是丢掉一个充分大的有限片集以外的部分，其平方 Hellinger 费用随意小于 $\varepsilon\tau$。这一步不声称丢掉部分的两份总质量各自小于 $\varepsilon\tau$。

## 固定剂量的外区

取任意光滑紧支权 $\chi(x,y)\ge0$，支在正象限，比较[局部反演 (2)][inverse]与独立版本乘此权和 $(1+u)^{-3}$ 后的推前。存在有限根比集 $D$ 及常数 $M_*,C$，使在
$$
         E_{R,M}=\{u>0: |u-c|>M\delta\quad(c\in D)\}
$$
上的变差至多
$$
          C\tau^2+C\frac{\tau^2}{M\delta}
                         \qquad(M\ge M_*).                          \tag{6}
$$
此处 $\tau/\delta$ 有界，常数可依赖该上盖、窗及截断，$R$ 可在固定 $M$ 后取充分大。

以光滑单位分割分成单根与双根的图。无根处忽略。单根图的 $C^1$ 换元、推前密度由[局部反演 (3)][inverse]相差 $O(\tau^2)$。在双根图用该稿 (4) 的
$$
      D_1=m(x)/h(x),\qquad E_1=n(y)/(k(y)L_R(x,y)),\qquad
                   D_1 E_1=-\tau^2 .
$$
这里 $D_1$ 与有限根比集 $D$ 不同。双根对应 $c\in D$。取 $|D_1|\ge|E_1|$ 的分支，另一支交换坐标。因 $|u-c|\asymp|D_1|+|E_1|$，在外区 $|D_1|\ge c_0 M\delta$。用 $D_1$ 为参数，横线 $y=y_0$ 改为曲线
$$
      (n/k)(y)=-\tau^2 L_R(x,y)/D_1,\quad
      |y-y_0|\le C\tau^2/|D_1|,\quad
      |dy/dD_1|\le C\tau^2/D_1^2 .
$$
由 $C^1$ 局部控制与 $(n/k)'(y_0)>0$ 直接得此式。积分掉 $y$ 时，[局部反演 (3)–(4)][inverse]中的磁权因子给
$$
        \frac{|D_1-(n/k)(y)+O(\tau^2)|}
             {|D_1(n/k)'(y)+\tau^2\partial_y L_R|}
              =\frac1{(n/k)'(y_0)}+O(\tau^2/D_1^2).
$$
其余系数全光滑。$M_*$ 足够大，沿此支 $u=x/y$ 对 $D_1$ 的导数与独立横线版相差 $O(\tau^2/D_1^2)$，故绝对值有统一正下盖。反解到同一 $u$ 时，两个 $D_1$ 相差 $O(\tau^2/|D_1|)$。在略大于光滑权支撑的图中计算，图边缘无截断跳跃。分支在 $|D_1|=|E_1|$ 的另一端只到 $|u-c|=O(\tau)$，已被删去。于是外区密度差至多 $C\tau^2/|u-c|^2$，积分得 (6)。竖线分支同样在以 $n/k$ 为主参数的对称图上计算。

## 合并

先取任意有限个不同中心 $c$ 和固定 $M$，相应区间 $|u-c|\le M\delta$ 最终互不相交。按[局部反演 (1)][inverse]，每一处原测度除以 $\delta$ 再换元都按总变差收敛，权 $(1+u)^{-3}$ 可直接传递。故这些区间的平方 Hellinger 距离之和除以 $\delta$ 收敛到 (1) 对应的有限部分及 $|s|\le M$ 的积分。先扩展有限表再送 $M\to\infty$ 得 (1) 的下盖。因为 (4)–(5) 已给全量 $O(\delta)$，右侧级数有限。

反向先按 (5) 各取一个有限片集，使与独立版本比较的余部费用至多 $\varepsilon\tau_Z$。用 (6) 取两表全部有限中心的并作删去区间，取固定 $M$ 再送 $R\to\infty$。在剩余区域把每条切线与 $P_0$ 比较，对有限片用 (6)，其余用 (4)。由正测度相加的不等式及三角不等式，除以 $\delta$ 后的上极限至多 $C\varepsilon+C_\varepsilon/M$。先送 $M\to\infty$，再送 $\varepsilon\downarrow0$，便得上盖。这里没有把两条场律的高剂量片逐块直接相减。

同一尾部控制还给
$$
      \int |dP_{Z,R}-dP_0|=o\!\left(\tau_Z\log(e/\tau_Z)\right).
                                                                    \tag{7}
$$
确实对[路径稿 (8)–(10)][variation]保留一次积分的对数后，除以 $\tau_Z\log(e/\tau_Z)$ 可用 (5) 的同一可和上盖。每个固定片的变差为 $O_{\lambda,\mu}(\tau_Z)$，由 (6) 及[局部反演 (5)][inverse]的有限中心内区质量界取得。逐片支配收敛给 (7)。此处尚未去掉全变差的对数。

[chart]: chart.md
[inverse]: inverse.md
[variation]: variation.md
[resonance]: ../sector/resonance.md
