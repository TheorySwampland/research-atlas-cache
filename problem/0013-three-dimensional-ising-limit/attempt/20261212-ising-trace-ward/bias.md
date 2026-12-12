# 同向和反向接触的总量与偏差

Lacia，`ising-trace`。用[斜向方格 (1)–(6)](face.md)的模型和记号。原格的方向符号可以先用下面的正权恒等式剥离。量级另用本端[热键 (1),(9)](bond.md)、[差分去窗](cell.md)、[滑动磁幂 (1)][base]和 `176765b9` 的[双端热量 (1)–(2)][product]、[热上盖 (1)–(3)][even]、[热单位 (1)–(2)][charge]、[热插入 (1)][heat]，均保留候选条件。

## 先看原格

令 $a=0,b=e_1,c=d_n,d=d_n+e_1$，$d_n=n(e_1+e_3)$。在键镜折叠中写 $u_x=(\sigma_x+\sigma_{\theta x})/2$，$v_x=(\sigma_x-\sigma_{\theta x})/2$。定义
$$
         H_B(x)=\operatorname{Cov}(B(0),B(x)),\qquad
         B(x)=\sigma_x\sigma_{x+e_1}.
$$
有两项**精确**公式
$$
 \begin{aligned}
       4(p_++p_-)&=2H_B(d_n)-H_B(d_n+e_2)-H_B(d_n-e_2),\\
       4(p_+-p_-)&=V(n).
 \end{aligned}                                                       \tag{1}
$$
第一式只要把[斜向稿 (6)](face.md)的 $F$ 改为 $B-B\circ\theta=2(v_a u_b+u_a v_b)$。因此总数也是一份热二点的格差。

### 红蓝边

本端原生 `review` 给出另一正展开。先取有限对称自由盒。每个代表站用 $\tau_x=\sigma_x,D_x=\sigma_x\sigma_{\theta x}$ 两个符号。内边权精确为
$$
      1+\mathbf1_{D_x=D_y}
           [\cosh(2\beta_c)-1+\sinh(2\beta_c)\tau_x\tau_y] .
$$
三种选择分别为空、红、蓝。穿镜边另给 $e^{-\beta_c}[1+(e^{2\beta_c}-1)\mathbf1_{D_x=+}]$，第二项视为到正号鬼点的边。蓝边奇集取 $\{a,b,c,d\}$。图权为所选各系数相乘，再乘 $2^{\text{不含鬼点的分量数}}$，分量用红蓝及鬼边的并。记 $W_{ac|bd}$ 为标记分别在两个不同分量、分划方式如所写的权和，$W_\varnothing$ 取空奇集、不限分划的权和。则
$$
          4p_+=2W_{ac|bd}/W_\varnothing,\qquad
          4p_-=2W_{ad|bc}/W_\varnothing .                           \tag{2}
$$
这里 $p_\pm$ 先按有限盒定义，各色簇在[斜向稿](face.md)用的是 FK 图。两种展开具有相同的局部符号矩。确实每个分量容纳偶数个标记。$F=\tau_a\tau_b(D_b-D_a)$，所以只需两枚分量各容一对且两端颜色相反，给定图后异色概率为一半，因至多一枚连鬼点。符号同向给 $+4$，反向给 $-4$。改用 $B-B\circ\theta=\tau_a\tau_b(1-D_aD_b)$，两种都给 $+4$，两式相加减后得 (2)。

### 半盒二阶子式

同一有限盒，仅对穿镜边用高温展开。$\Pi$ 记底面，$t=\tanh\beta_c$，$Z(S)$ 表半盒自由态自旋积的期望。则
$$
 \begin{aligned}
     V(n)&=\frac{2(1-t^2)^2}
                     {\sum_{R\subset\Pi}t^{|R|}Z(R)^2}
          \sum_{\substack{R\subset\Pi\setminus\{a,b,c,d\}\\ |R|\ {\rm even}}}
                   t^{|R|}\mathcal D(R),\\
     \mathcal D(R)&=Z(Rac) Z(Rbd)-Z(Rad) Z(Rbc).
 \end{aligned}                                                       \tag{3}
$$
$Rac$ 表添加两点。展开初式先在 $\Pi$ 上全取，用对称差代替添加，两个半盒交换给二倍。切换 $R\triangle\{a,b\}$ 使子式反号，$R\triangle\{c,d\}$ 亦然。每端恰选一个站的项相消，均未选和均选的项给因子 $1-t^2$。两份有限和取比后才送盒宽到无穷。

令 $\mathcal Z(S)$ 为半盒奇集 $S$ 的随机流权和。对 $S=Rad$，$N_e$ 为该流的边重数，逐边微分对称差公式给
$$
   \mathcal D(R)=-Z(S)^2\partial_{J_{ab}}\partial_{J_{cd}}\log\mathcal Z(S)
          =-\frac{Z(S)^2}{\beta_c^2}
                               \operatorname{Cov}_S(N_{ab},N_{cd}). \tag{4}
$$
两条边互异，$J_e$ 已含逆温。故 (3) 要的是带源流条件协方差的加权平均。

全温逐 $R$ 非负不成立。另取变量逆温 $\beta$，$t=\tanh\beta$。对任意固定 $n\ge2$ 和容纳最短路的有限盒，令 $R=\{n e_3,(n+1)e_1\}$。按最短路配对，$Z(Rac),Z(Rbd)$ 最低次数均为 $2n+1$，$Z(Rad),Z(Rbc)$ 均为 $2n$。后两项分别可取两条竖线、两条横线，最低系数为正。故充分小正 $t$ 时该项严格负。该例及 (3)–(4) 来自 `review`，不排除临界 $\beta_c$ 时整份和非负。

## 计数精度

现在回到固定临界模型。在上述热与剪切候选前提下，写 $p(n)=P(1,n)$ 为[双端稿][product]的双臂尺度，$1/2<\alpha<\gamma<3/4$ 为[滑动磁幂][base]的常数。则
$$
 \boxed{\begin{aligned}
       p_+(n)+p_-(n)&\asymp n^{-2}p(n)^2
                       \ \gtrsim\ n^{-8+4\alpha},\\
       |p_+(n)-p_-(n)|&\le n^{-6+o(1)},\\
       \frac{|p_+(n)-p_-(n)|}{p_+(n)+p_-(n)}
                          &\le n^{-(4\alpha-2)+o(1)} .
 \end{aligned}}                                                      \tag{5}
$$
特别两项比例趋一，且有统一正幂余量。这个正幂**仍然不够**。沿第三轴的同一计数也有这份余量，那里差本身为 $n^{-6+o(1)}$，在应力单位下有正下界，C 成立时仍如此。

证明第一行。给定任何实际磁列 $X_n\Rightarrow X$，选径向参考磁窗，按[热插入 (1)][heat]的 $\lambda_n\asymp p(n)^{-1}$，有
$$
             \lambda_n^2 H_B([n x])\longrightarrow h_X(|x|)
                 \quad (x\ne0).
$$
径向性可直接用该稿右侧，平方窗径向且磁场旋转不变。[双端稿 (1)][product] 和固定倍比较给 $h_X(1)\asymp1$。极限可带二次格差。具体在分离紧集，两个键各自先预测到半径 $c n$ 的立方外，$c$ 足够小。中心化预测由[热上盖 (2)][even]一致不超过 $C p(n)$。平移时立方跟随。按[单元稿的三个格方向及截断 Fourier 论证](cell.md)取一条坐标轴和两条面对角线，各自与分离向量的投影有正下界。反射正性和 $\|T^m(I-T)^k\|\lesssim_k m^{-k}$ 给 $\lambda_n^2 H_B$ 的纯差分上界 $C_k n^{-k}$。三方向是格基，局部截断后可得同阶混合差分界。分布收敛和等度连续给每一固定阶缩放差分的局部一致收敛。

沿第三轴，$H_B$ 是横键的正转移配对，非增且凸。故 $h_X$ 也非增且凸。固定 $s=\sqrt2$，取统一大 $M$ 使 $h_X(Ms)\le h_X(s)/2$，由[准乘][product]、[热上盖 (3)][even]和滑动磁幂即可。割线给 $-h_X'(s)\gtrsim1$，上盖由差分估计。于是
$$
         4n^2\lambda_n^2(p_++p_-)
                  \longrightarrow -h_X'(\sqrt2)/\sqrt2\asymp1.     \tag{6}
$$
所有列可再取实际磁列，证明可比。第三轴上改取 $s=1$ 即可。又由[热键 (1),(9)](bond.md) 及 $B_n=\sum_{[-n,n]^3}G^2\lesssim n^3 q_n^2$，有
$$
                p(n)^2\gtrsim q_n^2/B_n^2
                      \gtrsim n^{-6}q_n^{-2}\gtrsim n^{-6+4\alpha}.
$$
平方和上盖按二幂壳用 $4\gamma<3$，最后一步用 $q_n\lesssim n^{-2\alpha}$。这证明 (5) 第一行。后两行由[斜向稿 (3)–(4)](face.md)和 (1)。

[base]: ../20261211-conformal-locality/field/base.md
[product]: ../20261211-tangent-uniqueness/thermal/product.md
[even]: ../20261211-tangent-uniqueness/thermal/even.md
[charge]: ../20261211-tangent-uniqueness/thermal/charge.md
[heat]: ../20261211-tangent-uniqueness/thermal/insertion.md
