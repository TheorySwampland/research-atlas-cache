# 均匀磁场下逐站定号的剪切和径向迹响应

Lacia，`ising-trace`。在题定模型上用[固定无迹模板 (1)](unit.md)及[接触常数 (1)](coefficient.md)的 $\Theta^\circ$。均匀 $h$ 是直接进入指数的实源。逐站符号只需非负镜像键、均匀非负源、原格的两种镜和两个正常数。其定量后果另用[实源 Ward](background.md)、[总磁化响应](susceptibility.md)和所引的全部候选输入。

## 一个逐格符号

记 $n=x/|x|$，取 $h\ge0$。则对每个 $x\in\mathbb Z^3\setminus\{0\}$，
$$
         \boxed{\qquad
              A_h(x)=-n^{\mathsf T}
                    \operatorname{Cov}_h(B(x),\sigma_0)n\ge0 .
         \qquad}                                                     \tag{1}
$$
甚至每个交叉项和每对对角差的贡献分别非负。以下只用格点恒等式。均匀背景下 $E_h B=0$。

采用 `t16y` [四颜色 (1)][color]（`ed15d3d8`）的符号
$$
       Z_{ab}=\frac{(-1)^{ab}}4\sum_{\mu,\nu=\pm1}
                                      \mu^a\nu^b \sigma_{\mu,\nu}.
$$
在有限镜像自由域中，均匀场在每个轨道的指数中只加 $h$ 乘轨道大小再乘 $Z_{00}$，故幂级数正性保留。同样适用于下列两种正交镜。对过站的两张斜镜，用 $u=x_i+x_j,v=x_i-x_j$，每条最近邻边的两个投影都不越过零线。选闭象限代表时，恰在零线上的端点若有额外稳定子，可同时保持另一端在闭象限；两端分别在不同零线上时，选择两反射使两端非零坐标均非负。边轨道求和仍为同色配对的非负线性组合。对两张半格键镜，穿镜边沿法向，轨道求和是各色模长平方的有号线性组合，在型号固定后只给正的权。这里的型号是该轨道所属的单色或四色绝对值，符号条件分布不变；其余边仍用同色展开。分别取相应镜像域自由耗尽。

把键中心平移到零，以另一个单磁点 $y=-x$ 作测试。在斜镜坐标中取 $e_i$ 为正角，则
$$
      P_i-P_j=-2\sigma_0 Z_{11}(e_i).
$$
磁腿只保留同一双奇分量，即 $-\operatorname{sgn}(y_i^2-y_j^2) Z_{11}(|u|,|v|,y_\perp)$，次数为零处用对称性。因此 $(x_i^2-x_j^2)E_h[(P_i-P_j)\sigma_y]\ge0$。用
$$
       \sum_i x_i^2(P_i-\bar P)
                   =\tfrac13\sum_{i<j}(x_i^2-x_j^2)(P_i-P_j)
$$
即可处理对角部分。

对 $ij$ 方格取两条半格镜，中心为 $z_c$。方格两对角积差 $F_{ij}=-8 Z_{00}Z_{11}$，见[斜向稿 (2) 后](face.md)，也可直接用四枚自旋的平方为一展开。磁点 $y$ 在对应象限的双奇分量带 $-\operatorname{sgn}((y_i-z_{c,i})(y_j-z_{c,j}))$。四个相邻方格均有 $z_{c,i},z_{c,j}\in\{\pm1/2\}$。当 $x_i x_j\ne0$ 时该乘积符号就是 $\operatorname{sgn}(x_i x_j)$。故 $x_i x_j E_h[\bar F_{ij}\sigma_y]\ge0$。按[固定定标 (1)](unit.md)的两个负号即得 (1)。此推导不能把磁腿换成另一份偏离双镜交线的应力模板。

## 真正守恒的是补过磁源项的张量

取 $h=t a_R$，$t$ 在固定正紧段，$a_R=R^{-3}/g_R$，$g_R^2=q_{\lfloor R\rfloor}$。置
$$
      M_h(x)=\operatorname{Cov}_h\big(T^\circ(x)+I h\sigma_x,
                                                  \sigma_0\big).
$$
对任意光滑紧支速度 $v$，存在 $\epsilon>0$ 使
$$
       \left|\sum_x Dv(x/R): M_h(x)\right|
                                \le C_v g_R R^{-\epsilon}.          \tag{2}
$$
常数在支撑半径和固定有限阶光滑范数上至多多项式增长。说明去掉磁窗的一步。

先以 $h_i=a_R(t+s f(i/R))$ 作局部变动，其中 $f$ 光滑紧支，支在固定半径内，各固定所需阶上盖为一。对小实 $s$ 以[实源 (1)](background.md)在速度支撑上作比较。左边有号表达式对 $s$ 的二阶导数有界。确实，实轴上全体积变源相对均匀源有精确的密度比。在任一锚点的半径 $2R$ 内按[局部实源 (1),(3),(4)](source.md)与[实源稿 (3)](background.md)使用 $t+s f$，未除分母时 $R^3 T^\circ$ 的复指数配对在固定圆盘上有共同界。外侧的变源指数只读固定倍盒，实部绝对指数矩由条件磁矩及其均匀场版本支付。第二项为求和磁窗，二阶导数直接用固定次矩。因此以步长 $R^{-\epsilon_0/2}$ 取差商，可从 $R^{-\epsilon_0}$ 余量取得一次导数的严格幂。微分 $f$ 本身贡献
$$
       a_R m(h)\sum_x\operatorname{div}(fv)(x/R)=O_{N,f,v}(R^{-N})
$$
由格和与积分比较，取固定有限个导数已有所需精度。剩余即
$$
 \left|\sum_x Dv(x/R):
     \operatorname{Cov}_h(T^\circ(x)+I h\sigma_x,X_R(f))\right|
                                      \le C_{v,f} R^{-\epsilon}.    \tag{3}
$$
若 $v$ 支撑很大，将其分成单位大小的速度求和，片数按体积计。磁测试 $f$ 始终留在原先固定盒。对每一片，复指数上盖只须按该片附近作条件估计及对磁窗的固定支撑付费，常数与两盒间距无关。若 $f$ 的光滑上盖大，先缩小后对 (3) 线性恢复。故只需有限阶范数的多项式上盖。

选积分一的光滑紧支概率窗 $w$。对 $(y,z)\mapsto w(y)v(z-y)$ 在 $y$ 上用紧盒 Fourier 展开并乘固定光滑外截断，得 $\sum_k f_k(y)v_k(z)$，可按实部虚部分开。$f_k$ 固定阶范数至多频率的固定幂，$v_k$ 同阶范数由比该幂多五阶的分部积分取得可和性，支撑半径至多 $C+\operatorname{rad}(\operatorname{supp} v)$。对 (3) 逐项用 $f_k,v_k$ 后求和，左边差一共同因子就是 (2)，因为平稳性将 $x,y$ 改成 $x-y,y$，且
$$
            a_R\sum_y w(y/R)=(1+o(1))/g_R .
$$
这一步只处理光滑二变量核，未对格上单点取任意短距的反射差商。


## 径向检验和远尾

取任意非负、非增、非零的光滑紧支径向窗 $\psi(|x|)$。定义
$$
        \chi(r)=\frac3{r^3}\int_0^r s^2\psi(s)\,ds,\qquad
        w(r)=-r\chi'(r)=3(\chi(r)-\psi(r))\ge0 .
$$
用零处的光滑延拓。则有
$$
 \boxed{\quad
    -\sum_x\psi(|x|/R)\operatorname{tr}M_h(x)
         =\sum_{x\ne0} w(|x|/R) A_h(x)+O_\psi(g_R R^{-\epsilon}) .
 \quad}                                                             \tag{4}
$$
$\epsilon$ 可再缩小。事实上对 $v(y)=y\chi(|y|)$，
$$
              Dv(y)=\psi(r)I-w(r)(nn^{\mathsf T}-I/3) .
$$
无迹部分只配 $B$，故 (2) 给 (4)。因速度不紧支，实际在半径 $L=R^\delta$ 外再作固定形状光滑截断，$\delta$ 固定充分小以吸收 (2) 的多项式。去截断的费用如下。

在 $l\le |x|_\infty<2l$、$l\gtrsim L R$ 的环带，把整个 $T^\circ$ 截到同一半径 $D_m\asymp l/32$。局部项由[正场全表赔率][mass]给每站 $C(1+l/R)^C e^{-c l/R}$，逐站求和有任意幂小量。截断尾的逐站上盖单独求和未必能保留 $g_R$。应先利用平稳性将整带的误差 $U_m=T^\circ-T^{[m]}$ 移到零点，另一端成为有界权的中心化磁和。对任意此类权（上确界一），由[外壳 (2)](shell.md)和[正场二点 (2)–(3)][mass]，
$$
  \left|\sum_{l\le |x|_\infty<2l}
          f_x \operatorname{Cov}_h(U_m(x),\sigma_0)\right|
      \le C l^{-3-\tau} l^{3/2}\sqrt{\chi_{\rm mag}(h)}
      \le C l^{-3-\tau} l^{3/2}R^{3/2}g_R .
$$
这里 $\chi_{\rm mag}(h)=m'(h)$。二幂求和有严格幂，且可先取绝对值对应的确定符号。故允许截断梯度和速度尾两项。对 (4) 右侧另有逐站非负性。

## 得到的严格符号和限制

对同一 $\psi$，由 GKS，$\Gamma_h(0,x)=\operatorname{Cov}_h(\sigma_0,\sigma_x)\ge G(0,x)-m(h)^2$。在半径足够小的固定比例环带，$G(0,x)\ge2 m(h)^2$ 且 $\psi$ 有严格正下界，故 $h\sum_x\psi(|x|/R)\Gamma_h(0,x)\gtrsim_\psi g_R$。于是 (1),(4) 立即给
$$
 \begin{split}
      \sum_x\psi(|x|/R)\operatorname{Cov}_h(\Theta^\circ(x),\sigma_0)
          &\le -3h\sum_x\psi(|x|/R)\Gamma_h(0,x)+O_\psi(g_R R^{-\epsilon})\\
          &\le -c_\psi g_R
 \end{split}                                                        \tag{5}
$$
对充分大 $R$ 成立。绝对值反面 $C_\psi g_R$ 由同一实源方法取得。把磁点移到 $-x$，在原点用[局部实源](source.md)对 $h+s a_R\psi$ 求一次导数，未除分母和实分母的估计同 (3)，于是 $R^3 a_R$ 乘 (5) 左端一致有界。若 $\psi(0)=1$，结合[总磁化协方差 (1)](susceptibility.md)，对补窗 $1-\psi$ 的 $\operatorname{tr}M_h$ 总量还得到相反的弱符号，余量为 $O_\psi(g_R R^{-\epsilon})$。

(5) 没有用任何旋转极限来决定符号。它保留了靠近磁标的接触。在零场中混合的一个磁腿本来就因翻号而为零。不能把这一符号换成 $\operatorname{tr}T$ 自身的二点上盖，亦不能以此证明非零的分离迹。

[color]: ../20261211-scale-rigidity/mirror/quadrant.md
[mass]: ../20261211-tangent-uniqueness/entropy/mass.md
