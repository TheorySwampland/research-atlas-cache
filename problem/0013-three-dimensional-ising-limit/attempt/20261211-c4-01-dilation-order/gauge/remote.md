# 远端磁荷的速度平衡

本端 ising-c4-01。候选。使用[平衡稿][balance]及[整函数稿][root]的全部输入，另用 t13s [远端磁系数 (1)–(3)][charge]与 c4-07 [不变测度 (4)、(6)–(7)][avg]的强版。这里只读有限强度，尚未转移到硬钉。固定实强度的应用见[单源稿](source.md)。

## 规范和结论

记 $W=W_X=X/\sqrt{C_0(X)}$，$C_0$ 是固定分离参考二点，$\sigma_t$ 是归一伸缩，点表示在 $t=0$ 的微分。用 $W$ 单位下的
$$
          \mathcal L_W(W(f))=\int f,\qquad
          Q_W(f)=\frac{\mathcal L_W(e^{W(f)})}{E e^{W(f)}} .
$$
对任意实 Schwartz 窗附近的小复邻域，$Q_W(f)$ 有共同的解析延拓。若 C 失败，取[变号稿][sign]的非零不变测度 $\mu$。在无穷测度情形，具体取[平均稿][avg]从离散不变测度连续平均给出的版本，满足 (P)。则 $Q_W(f)$ 及其与[整函数稿 (1)][root]中读数的任意有限 $C^1$ 组合 $G$ 有
$$
      \boxed{\qquad
          \int |\dot G|\,d\mu<\infty,\qquad \int\dot G\,d\mu=0,\qquad
          \int (G\circ\sigma_t-G)\,d\mu=0
              \quad(t\in\mathbb R).
        \qquad}                                                     \tag{1}
$$
最后一项绝对可积。也允许在给定的窗上乘由方差等读数确定的有限标量。对小的共同复扰动邻域，上盖可取为 $C H(X)^\theta$，其中 $H$ 为[平衡稿 (3)][balance]，$\theta<1$ 可任意接近一，须先相应选择 $H$ 中的权指数。若用周期轨道上的概率，改用常数一即可，(1) 直接由沿流光滑性和不变性给出。

## 两组的点核

先假设 (P)。固定 $R\gg D\ge2$，$n$ 奇，$\mathbf x=(x_1,\ldots,x_n)$ 是半径 $D$ 球内的互异点，$R\le|y|\le 2R$。半径 $D$ 以下的最近邻距离仍截在一，用[平衡稿][balance]的 $d_i,d,W_*(\mathbf x)=\prod_i d_i^{-\beta}$，只算 $\mathbf x$ 这组，$n=1$ 时各值取一。$g(l)$ 表 $W$ 单位下轴距 $l$ 的二点平方根。用 $C_{n+1}^W$ 表实际的归一磁矩密度。对充分小的 $\rho>0$，
$$
  \boxed{\qquad
    |\dot C_{n+1}^W(\mathbf x,y)|
      \le C^n(n+1)^7 H(X) R^\rho\frac{g(R)^2}{g(D)}
                   W_*(\mathbf x) d^{-\beta-\rho}.
       \qquad}                                                      \tag{2}
$$
无微分时右边可去掉 $(n+1)^7 H R^\rho d^{-\beta-\rho}$。与[整函数稿 (2)][root]相比，重要的是保留 $g(R)^2$，在分母换成远端二点时恰好消去。

具体用[基本混合 (3)][mix]和其两端形式。若 $U,V$ 各为奇读数，支在中心相隔 $R$，宽度为 $l,h$ 的两枚盒内，$R\gg l,h$，则
$$
                |E UV|\le C\frac{g(R)^2}{g(l)g(h)}E|U| E|V| .      \tag{3}
$$
对每一端先向宽 $cR$ 的外壳投影，再用奇混合控制两枚条件均值即可。由原格平均传递或用[开壳条件独立][markov]。若指定内盒中任意 $U$，同式可把 $V$ 改为奇部相同的配对代表，在该内盒的稍外壳上、上确界至多 $C g(R)^2 E|V|/(g(l)g(h))$。的确先取对扩大后内盒的条件均值，对一切 $U$ 用 (3) 及翻号奇性，即得上确界。开壳条件独立使之只需扩大后的内邻壳。下文所有固定倍扩大均留出缓冲。

将 $\mathbf x$ 各腿投到宽 $c d_i$ 的不交小壳，乘积奇且模至多 $C^n W_*$；$y$ 腿投到固定小壳，模至多 $C$。由 (3) 得无微分版本。对速度用[平衡稿 (4)–(6)][balance]的 Ward 表示，相同半径的每条腿扣去同一常数 $a_r$，在参考商微分中相消。

* 当迹限于 $\mathbf x$ 的 $O(D)$ 邻域时，先把 $y$ 腿改作外壳代表，宽度取足够大的固定倍 $D$，上确界为 $C g(R)^2/g(D)$。它与 $\mathbf x$ 的小壳及迹的全部替代支片分离。对每一近圈及中间圈用[平衡稿 (6) 与其后两段][balance]原估计，外读数多了上述上盖。近圈中的 $a_r$ 仍用距所考察腿为一的同一枚平移参考探针计算。中间圈在 $r>1$ 时的代价之和为 $C H D^\rho$，来自逐二幂求和 $\sum_{r\lesssim D} r^\rho$。
* 当迹在 $y$ 的固定邻域时，把 $\mathbf x$ 的小壳乘积改作 $y$ 附近的固定外壳代表，代价 $C^n W_* g(R)^2/g(D)$。近圈扣除的同一个 $a_r$ 不变。中间圈只需从 $r\asymp d$ 到固定大小，仍在 (2) 以内。
* 距 $\mathbf x$ 组中心为 $s$，$C D\le s\le c R$ 的二幂圈，把 $\mathbf x$ 组先投到宽 $c's$ 的外壳。奇混合给上确界 $C^n W_* g(s)/g(D)$。乘迹片后仍奇，迹片二次范数 $\le C H s^\rho$。再按 (3) 与 $y$ 腿配对，$g(s)$ 恰消掉。每圈只付 $C^n W_* H s^\rho g(R)^2/g(D)$。在 $y$ 附近从固定大小至 $cR$ 的各圈同理，$y$ 腿先投到宽 $c's$ 的壳，用 $C g(s)$，再同 $\mathbf x$ 配对。
* 其余距两组均 $\gtrsim R$ 的区域，两组分别用宽 $c R$ 的壳，乘积偶且模至多 $C^n W_* g(R)^2/g(D)$。宽 $O(R)$ 支片直接用迹界，往外的每个二幂圈 $s\gg R$ 再用偶混合多得 $(R/s)^{2\alpha}$，故可求和。参考积分中扣完近圈的余项费用只乘无微分磁矩，因而也有同一因子。

各区域取固定比例的光滑分割，片数与六阶导数的依赖同[整函数稿 (2)][root]。近圈的单腿项在各去窗前与完整的 $C_{n+1}^W$ 相乘，因为每个外代表在该配对上精确，故与参考项按腿数抵消。这证得 (2)。以上不要求微分无穷远端，也不要求控制任意图样下的带号二点相对误差。

## 宽距离同阶的远探针

取光滑非负概率窗 $\varphi$ 支在单位球内，$\rho_*$ 支在 $1<|x|<2$，令 $v_R(x)=R^{-3}\rho_*(x/R)$。取单位球上恒一的光滑紧支 $\chi$，$f_D(x)=\chi(x/D) f(x)$。定义
$$
     \Gamma_R=E W(\varphi)W(v_R),\qquad
     B_{R,D}(f)=
       \frac{E[W(v_R)e^{W(f_D)}]}{\Gamma_R E e^{W(f_D)}} .
$$
有 $\Gamma_R\asymp g(R)^2$，且
$$
          |\dot B_{R,D}(f)|\le C H R^\rho D^\beta .                \tag{4}
$$
取固定实窗附近的小复邻域，使 $E e^{W(f_D)}$ 对充分大 $D$ 一致离零。对 $\Gamma_R$ 用 (2) 的双点特例，$D$ 可取固定。对分子将 $\mathbf x$ 积分，按[磁阶稿][forest]的计数，在第 $n$ 阶只须付 $C_f^n n^{\beta n/3}$，带 $1/n!$ 后可绝对求和。无微分时同样成立。对局部分母用[整函数稿][root]的速度界，得 (4)。对有限固定 $R,D$，这两个幂级数及其有限组合都有 (1)，带一腿的指数可视为在窗参数处求一次导数，或直接取 Taylor 截断。

以下估计函数值和速度的逼近。设 $\epsilon_0>0$ 为[远端首项 (2)][charge]的余幂，取任意充分大 $m$，在
$$
       \sup_x(1+|x|)^m (|f(x)|+(1+|x|)|\nabla f(x)|)\le C_m
$$
的上述邻域内一致有
$$
     |B_{R,D}-Q_W|+|\dot B_{R,D}-\dot Q_W|
           \le C_m\left[D^\beta(D/R)^{\epsilon_0}
                               +D^{-m+3+\beta}\right].             \tag{5}
$$
先证函数值。将[远端首项][charge]的 (2) 对远站按 $v_R$ 积分，取切线与 $W$ 单位，得到任一宽 $C D$ 局部读数 $L$ 有
$$
   |E[L W(v_R)]-\Gamma_R\mathcal L_W(L)|
          \le C g(R)^2 D^\beta(D/R)^{\epsilon_0} E|L| .             \tag{6}
$$
用同一首项比较 $\varphi$ 代单站，$|\mathcal L_W(L)|\le C D^\beta E|L|$。同式允许 $v_R$ 换成固定环带内任意有界有号窗的宽 $R$ 缩放，同时把 $\Gamma_R$ 中的远腿作相同替换，常数乘远窗的绝对质量。指数读数由截断及 Wick 延拓。

$\mathcal L_W(e^{W(f)})$ 对非紧支窗按 $D,2D,\ldots$ 的截断极限定义，差分的 $L^1$ 范数由 $C_m D^{-m+3}$ 上盖，因二点局部可积、远处有界及指数矩控制。乘 $D^\beta$ 后各圈求和，给 (5) 的第二项。含固定条同类磁窗腿时同理，复邻域局部一致，故有解析性。特别该定义与截断方式无关。

为证导数版，写 $W_{\sigma_t X}=c(t)W_X(e^t\,\cdot)$，$c(0)=1$，$c(t),c'(t)$ 在紧时间区间有一致上盖，$c(t)$ 有正下界。令 $S_t f(x)=e^{-3t} f(e^{-t}x)$。则
$$
          Q_{W_{\sigma_t X}}(f)=c(t)^{-1}Q_W(c(t) S_t f).
$$
由 (6) 或[磁荷稿 (1)–(3)][charge]，保质量换元时局部参考探针和远端探针共同推前给同一极限。对于 $B_{R,D}$，同一公式只须把 $\varphi,v_R$ 也改为 $S_t\varphi,S_t v_R$ 并用 $S_t f_D$。因此微分误差时

* 窗及 $c(t)$ 的微分只多一条局部磁腿 $W(c'(0)f_D-\operatorname{div}(x f_D))$。沿用 (6) 与截断尾界。
* 远探针的微分只把 $\rho_*$ 换成 $-\operatorname{div}(x\rho_*)$，仍是固定环带有号窗，可在 (6) 的两项同时替换。这里选择远探针的宽度与距离同阶，故无 $R$ 因子损失。
* 近端 $\varphi$ 的微分质量为零，故其与远探针的配对经 (6) 及 $\mathcal L_W(W(g))=\int g$ 有余幂。$\Gamma_R$ 的全导数至多 $C g(R)^2$，因两条推前导数各自仍有固定绝对质量，位置间距仍可比于 $R$。

于是对 (6) 左侧的**差**求导后仍有相同误差阶，取商给出 (5)。没有把一份仅已知数值小的余项直接微分。特别 $\dot Q_W$ 存在且连续。

## 在无穷不变测度下取极限

需要 $\int H^r\,d\mu<\infty$ 对某个 $0<r<1$ 成立，即使 (2) 中的 $\rho$ 很小。这可由[平均稿 (3)–(6)][avg]的具体构造读出。用该稿的离散不变测度 $\mu_0$ 和函数 $D_0$（其 (3) 中的 $D$），有 $\int D_0^r\,d\mu_0<\infty$。对[平衡稿 (3)][balance]中所需的任一分离有限表 $\mathcal P$，按[平均稿 (4)][avg]在时段 $[0,2\tau]$ 上积速度，有
$$
   \sup_{0\le s\le\tau}
          \max_{\mathbf p\in\mathcal P}
          |M_{\mathbf p}(\sigma_{s+\tau}X)-M_{\mathbf p}(\sigma_s X)|
             \le C_{\mathcal P}(D_0(X)+D_0(\sigma_\tau X)).
$$
应用于每个 $\sigma_{j\tau}X$，乘 $e^{-\rho |j|\tau}$ 后取上确界、取 $r$ 次幂，按离散不变性及指数权的可和性即可对 $\mu_0$ 积分。故 $\mu$ 经连续平均后有
$$
                         \int H(X)^r\,d\mu(X)<\infty .              \tag{7}
$$
若 (P) 成立且所取为有限不变概率，(7) 直接成立。这里 $\tau$ 取平均稿构造所用时间步长，$\mathcal P$ 可按所选小 $\rho$ 换表。

令 $D=R^\delta$。取 $\delta>0$ 充分小，再取 $m$ 充分大，使 (5) 的右边为 $O(R^{-\epsilon_0/2})$。置 $\lambda=\epsilon_0/2$、$\eta=\rho+\beta\delta$，则
$$
             |\dot B_{R,R^\delta}|\le C H R^\eta,\qquad
             |\dot Q_W-\dot B_{R,R^\delta}|\le C R^{-\lambda}.
$$
$\eta$ 可任意小，取 $\theta=\lambda/(\lambda+\eta)>r$。在 $H$ 小时用 $R\asymp H^{-1/(\lambda+\eta)}$ 得 $|\dot Q_W|\le C H^\theta$，$H=0$ 时令 $R\to\infty$。在此平衡值以下的 $R$，第一式也给 $C H^\theta$，以上的 $R$ 由第二式及 $\dot Q_W$ 给同一上盖。$H$ 离零时直接用 (5) 在固定 $R$ 和 $H$ 有界即可。由 (7) 这是一份可积上盖，故可在有限 $R,D$ 的 (1) 中传递到 $Q_W$。有限 $C^1$ 组合用共同紧值域和链式法则。实窗乘有限参数时缩小共同复邻域，再用 Cauchy 估计传递固定次窗导数。最后沿流积分用不变性给 (1) 的末项。

## 适用范围

以上结论限于固定的有界强度集合。若只给[平均稿][avg]里对应 $r>1$ 的弱版，无穷测度上的 (7) 不能以同一方式支付 $H^\theta$。对任意一个切线仍有 (2)、(4) 和 (5) 的点态估计，其中 (2)、(4) 使用 (P)。

[balance]: balance.md
[root]: root.md
[forest]: forest.md
[sign]: sign.md
[avg]: ../../20261211-ising-c4-07-radial-comparison/orbit/average.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[mix]: ../../20261211-conformal-locality/field/base.md
[markov]: ../../20261211-tangent-uniqueness/box/markov.md
