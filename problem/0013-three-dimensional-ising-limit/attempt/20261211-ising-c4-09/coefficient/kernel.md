# 对数积分的谱表示与 Markov 核

沿用[磁荷对数积分 (1)](entropy.md) 的假设及记号。$m(f)=\int f$，$f\ge0$ 光滑紧支非零。先在实际切线上写出，原格有限支撑站权有相同形式。

## 带权零点

以 $r_j>0$ 列 $M_X(t f)$ 各正根。在 $J_X(t f)=Q_X(\mathrm i t f)/\mathrm i$ 的 $r_j$ 处写主部 $p_j/(r_j-t)$。由 [t13w 离散极点表示](../../20261211-scale-rigidity/zero/orthogonal.md#非紧支窗及极点质量)
$$
      w_j=2p_j/r_j^2>0,\qquad
      \sum_j w_j=m(f),\qquad
      Q_X(t f)=\sum_j \frac{t w_j}{1+t^2/r_j^2}.
$$
因此
$$
                 \boxed{\qquad E_X(f)=\sum_j w_j\log(1/r_j).\qquad} \tag{1}
$$
证明将 (1) 的磁荷积分在一处分割。两段各自同号，各自用 Tonelli。每个 $r$ 的标量积分为
$$
 \int_0^1\frac{1-(1+t^2/r^2)^{-1}}{t}\,dt
  -\int_1^\infty\frac{dt}{t(1+t^2/r^2)}=\log(1/r).
$$
两段均已有限，故带权级数绝对收敛。原格版本允许某些极点消去，取剩余的实际极点即可。

## 正算子

在 $f$ 限定的方向 $|u|,|v|\le C f$ 上定义
$$
       T_f(u,v)=D^2E_X(f)[u,v]
               =\int_0^\infty -D^2Q_X(t f)[u,v]\,dt .             \tag{2}
$$
这是逐槽非负且半正定的双线性型。GHS 给逐槽非负，半正定用 [实磁荷严格性 (1)](charge.md)，故 $T_f(u,u)>0$ 对非零受支配方向成立。以下给出积分与微分的细节。远端磁荷为正实场下单调凹的解析函数。记 $q(t)=Q_X(t f)$，则
$$
               \int_a^\infty -q''(t)\,dt=q'(a),\qquad
         0\le q'(a)\le \min\{m(f), C_D/a\}
                       \quad (a>0),
$$
其中 $C_D$ 只需固定支撑盒的磁荷上盖。逐槽非负给 (2) 的绝对值被 $C^2(-q''(t))$ 支配。沿 $f$ 的有限个受支配方向作充分小扰动，新基准窗在 $[f/2,2f]$，同样的积分尾界一致。在零附近用局部整函数及 Taylor 界即可微分。一次导数的大强度尾也可用 $|D Q_X(tf)[u]|\le C q'(t)$ 控制。这证明 (2) 及有限维连续二次可微。

沿 $t$ 积分一次还得
$$
                      T_f(f,u)=m(u).                              \tag{3}
$$
末端 $D Q_X(tf)[u]\to0$ 用同一 $q'$ 上盖。故对光滑有界实函数 $a,b$，
$$
           0\le T_f(fa,fa)\le\int a^2 f,\qquad
           T_f(f,fb)=\int b f.                                    \tag{4}
$$
上盖可先在原格用核元非负和 $(a_i-a_j)^2\ge0$ 得到，也可直接在切线上分割取证。具体地，对单位分解 $\sum\chi_i=1$，$f$ 的支撑上各片振幅足够小，置 $u_i=f\chi_i$。则 $T_f(u_i,u_j)\ge0$，第 $i$ 行和 $m(u_i)$，故 $T_f(\sum a_i u_i,\sum a_j u_j)\le\sum a_i^2 m(u_i)$。用 $T_f(f,f)=m(f)$ 控制分片余项后取极限。

以 $f\,dx$ 为测度，(4) 和 Cauchy–Schwarz 使 $T_f(fa,fb)$ 连续延拓为 $L^2$ 上的自伴正收缩算子。它还保持非负函数及常数一，故是 Markov 算子。这里没有断言其在零均值空间有统一的谱隙。

原格有限支撑版用格站代替光滑窗，半正定由 [实部下盖](minimum.md) 在小虚部处二次求导，再送远站。其余步骤相同，无须严格性。若 $m(\mu)=1$，在各正质量站上相应转移矩阵为
$$
               P_\mu(i,j)=\mu_j\,\partial_i\partial_j E(\mu).
$$
它可逆于 $\mu$，谱落于 $[0,1]$。

## 与通常相对熵的比较

对两个概率窗 $f,g$，若 $c f\le g\le C f$，将 (4) 沿线段积分两次，得
$$
       0\le E_X(g)-E_X(f)-D E_X(f)[g-f]
               \le \int g\log(g/f).                               \tag{5}
$$
右边利用 $s\mapsto\int[(1-s)f+s g]\log[(1-s)f+s g]$ 的二阶导数。左边是凸函数的 Bregman 差。尤其这个差不依赖场单位。两窗不同时左端严格。

更一般地，取有限个概率窗 $f_i$ 和概率权 $p_i$，令 $\bar f=\sum p_i f_i$。则
$$
   0\le \sum_i p_i E_X(f_i)-E_X(\bar f)
          \le \sum_i p_i\int f_i\log(f_i/\bar f)
          \le -\sum_i p_i\log p_i .                               \tag{6}
$$
去掉零权，先将 $f_i$ 换成 $(1-\epsilon)f_i+\epsilon\bar f$，以 $\bar f$ 为基准用 (5)。由固定盒上共同可积上盖传回 $E_X$，常规熵项用 $f_i/\bar f\le1/p_i$。原格同式成立。取 $f_i$ 为格上单站质量，得任意有限支撑概率表
$$
            0\le E(\delta_0)-E(\mu)\le -\sum_i\mu_i\log\mu_i.       \tag{7}
$$

若 $f_i$ 取同一窗的远隔平移，(6) 最后一个上界在各距离趋于无穷时达到。由 [t13w 多盒磁荷](../../20261211-scale-rigidity/response/addition.md) 和 GHS 上盖，$E_X(\bar f)\to\sum E_X(p_i f_i)$。小强度可用几何外的统一三次余项，或对固定有限窗用四点上盖控制，具体如下。正场 GHS 给 $\int v-D Q_X(v)[v]\le C\,m(v)\mathbb E X(v)^2$，因为双流删图在实场下给 $D Q_X(v)[v]\ge m(v)/Z(v)^2$，再用 Wick 指数上盖。故零强度到 $t$ 的积分余项由 $C m(v)t^3\mathbb E X(v)^2$ 上盖，$v=\bar f$ 的方差不随平移发散。最后用 [齐次式 (3)](entropy.md#归一化和传递) 即得。

## 等价的有限混合判据

在 [原格判据 (2)](entropy.md#原格判据) 中，也可改为对每两个光滑紧支概率窗 $f,g$，仅要求
$$
 \tfrac12 E(\mu_R^f)+\tfrac12 E(\mu_R^g)
        - E\big((\mu_R^f+\mu_R^g)/2\big)                           \tag{8}
$$
有极限。由 (6) 这个数总在 $[0,\log2]$ 内。若它有极限，则两枚切线之差 $D(f)=E_X(f)-E_Y(f)$ 在概率窗锥的基底上保中点。沿线段连续，故仿射。由一次齐次性，延拓到整个非负窗锥后可加。平移不变性使 $D$ 必为积分的常数倍。具体取任两枚光滑紧支概率窗 $f,g$，将卷积 $f*g$ 分别视为 $f$ 和 $g$ 的平移平均。有限凸组合的 Riemann 逼近在固定支撑上光滑收敛，而 $D$ 对这种收敛连续。因此 $D(f*g)=D(f)=D(g)$。于是得到 [原格判据 (5)](entropy.md#归一化和传递)，后续同稿。反向由 (4) 的格极限和线性项抵消即可。当前尚未证明 (8) 在真实原格收敛。
