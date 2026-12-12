# 两张周期立方格只在同一个位置切开一次

用 t13s 的[同一形状周期图表](../../20261211-tangent-uniqueness/entropy/chart.md)及其全尺度输入，把[有限表角度估计](angle.md)里的方向平均换成固定的一刀。这里比较两张边长为 $R,kR$ 的三维周期立方格，$R\ge4$ 为偶数，$k\ge1$ 整数且不限制大小。每一对都用同一块半环面。有限格估计不需要连续旋转或任何切线的尺度律。

## 读数及结论

以 $\mathbb T^3=[0,1)^3$ 为共同坐标。在边长 $N$ 的最近邻周期格上取临界零场的真实周期律，记
$$
      X_N(x)=u_N\sigma_{\lfloor Nx\rfloor},\qquad
      u_N=N^3\Big(\operatorname{Var}\sum_i\sigma_i\Big)^{-1/2} .
$$
因此 $X_N(\mathbf1)$ 方差为一。取
$$
 U=\epsilon X_R+W,\qquad V=\epsilon Y_{kR}+W',
$$
按细格胞的归一指标作正交坐标，两份报告各自为本层信号加独立标准白噪声。$\epsilon>0$ 固定充分小。给定 $\lambda\ge1$，对两份报告作[正核缩放](../../20261211-tangent-uniqueness/higher/sinkhorn.md)，交叉奖励为 $\lambda\langle U,V\rangle$，记唯一桥为 $\pi$。定义
$$
      A=[0,1/2)\times[0,1)^2,\qquad B=A^c,\qquad
      \mathcal J(R,k,\lambda)=I_\pi(V_A;V_B\mid U).
$$
有一致于 $k,\lambda$ 的估计
$$
 \boxed{\begin{aligned}
    \lambda^{-1}&\le C_\epsilon
             \left(\sqrt{\mathcal J(R,k,\lambda)}+R^{-3/2+b}\right),\\
 \left|E\prod_{i=1}^m X_R(f_i)-E\prod_{i=1}^m Y_{kR}(f_i)\right|
       &\le C_{m,\epsilon}\prod_i\|f_i\|_\infty
             \left(\sqrt{\mathcal J(R,k,\lambda)}+R^{-3/2+b}\right).
 \end{aligned}}                                                       \tag{1}
$$
这里 $b<3/4$ 为[全尺度上幂](../../20261211-tangent-uniqueness/rigidity/upper.md)中的磁指数上盖，$f_i$ 可为任意有界实函数。

因此下列三者等价。

* 最近邻 Comparator C。
* $\lim_{R\to\infty,\ R\ {\rm even}}\sup_{k\ge1}\mathcal J(R,k,R)=0$。
* $\lim_{R\to\infty,\ R\ {\rm even}}\sup_{k\ge1}\inf_{\lambda\ge1}\mathcal J(R,k,\lambda)=0$。

第二条用 $R$ 作桥强度只是方便，换成任意统一趋于无穷的 $\lambda(R,k)$ 亦可。下文未证明这两个数之一趋于零。

## 周期信号的前件

设 $g_s^2=G(\lfloor s\rfloor e_1)$，指无限自由态，$s<1$ 时取一。两枚周期格点的格距为 $l$ 时，二点至多 $C g_l^2$。事实上在各点周围取半径 $l/8$ 的不交小盒，给定盒外自旋后各处均值由正边界臂上盖为 $C g_l$，两盒条件独立。小格距直接用一。反向取一枚固定小比例立方，利用[周期图表的局部密度比较 (2)](../../20261211-tangent-uniqueness/entropy/chart.md)的格上版本，其总磁化二阶矩至少为 $c N^6 g_N^2$。周期零场各项相关非负，故
$$
          u_N\asymp1/g_N,\qquad
    0\le E X_N(x)X_N(y)\le C d(x,y)^{-2b},                           \tag{2}
$$
$d$ 为单位环面最大范数距离。此处处于同胞或跨胞边界时只须 $1+l\gtrsim N d(x,y)$。由 Ding–Song–Sun 和 FKG，此核上盖对任意实场下的协方差也成立。信号逐坐标平方确定，给定报告只产生这种外场。故取 $\epsilon$ 固定充分小，两个报告的负对数密度 Hessian 均在 $[I/2,I]$。两边际协方差 $P,Q$ 满足 $I\preceq P,Q\preceq(3/2)I$。

## 同一粗胞内的导数

置 $J=\nabla m$，其中 $m(U)=E_\pi[V\mid U]$。令 $r=1/\lambda$，$a>0$ 由 $a^2+ra=1$ 定义。先证
$$
               E (J-aI)^2\preceq C(P+Q-2I).                          \tag{3}
$$
此式适用于一般满足上述曲率、协方差及高斯平移混合条件的边际。由[Fisher 稿 (3)–(5)](fisher.md)，两边 Fisher 矩阵 $F,G\preceq I$，因为各自等于负对数密度 Hessian 的均值。故
$$
 \begin{aligned}
 A_1=EJ&\preceq T_r(I,Q)
          =(Q+r^2I/4)^{1/2}-rI/2\preceq aI+C(Q-I),\\
 E J^{-1}&\preceq T_r(I,P)+rI\preceq a^{-1}I+C(P-I).
 \end{aligned}
$$
第一式直接在 $A_1F^{-1}A_1+rA_1\preceq Q$ 上用 $F^{-1}\succeq I$ 后配方。第二式对反向均值同样处理再用条件 Cramér–Rao。由 $J\preceq CI$，
$$
         (J-aI)^2\preceq C(J-2aI+a^2 J^{-1}),
$$
取期望证 (3)。

以 $D_i$ 表第 $i$ 个粗格胞，令 $L=J-aI$，$L_{ij}=\mathbf1_{D_i}L\mathbf1_{D_j}$，$f_i=f\mathbf1_{D_i}$。由 (2) 的行和及 (3)，
$$
           \sum_i E\|L_{ii}f_i\|^2
              \le C R^{-3+2b}\sum_i\|f_i\|^2 .                      \tag{4}
$$
总格距倍率不进入上盖。若 $f$ 不在有限表内，先按细格求胞平均，保留无穷范数上盖，读数的信号部分不变。

## 不同粗胞之间的角度替代

两份边际在同时平移整粗胞及坐标置换下不变，因最优桥唯一，联合律也不变。故切口 $A$ 经过这些变换所得的每一份互信息都等于 $\mathcal J$。在三轴中均匀选一轴，沿它将切口均匀平移整粗胞。用 $w_{ij}$ 表 $D_i$ 在第一半、$D_j$ 在第二半的概率。记两胞的环面格距为 $l_{ij}$，则
$$
       w_{ij}=\frac1{3R}\sum_{\alpha=1}^3
                 \min(|i_\alpha-j_\alpha|,R-|i_\alpha-j_\alpha|)
              \ge l_{ij}/(3R).
$$
于是由[单向条件互信息下盖 (5)](score.md)，
$$
   \sum_{i\ne j} w_{ij} E\|L_{ij}\|_{\rm HS}^2\le C\mathcal J,
   \qquad
   \sup_i\sum_{j\ne i}\|f_j\|^2/w_{ij}\le C\|f\|_\infty^2 .
$$
第二项按二幂距离带求和，每带 $l\asymp l_{ij}$ 至多花 $C(l/R)^2$ 乘无穷范数平方。逐行 Cauchy，合并 (4)，得到
$$
       E\|L f\|^2
           \le C\|f\|_\infty^2(\mathcal J+R^{-3+2b}).
$$
再由 Poincaré 得到 $m(U)(f)-a U(f)$ 的相同二阶界。此后[角度稿](angle.md)在常数窗使用全方差、在一般窗上展开条件中心化乘积的证明逐字适用，因两份信号恰有相同常数窗单位。这证明 (1)。

## 从周期表回到全格以及逆向

假设第三条。任取两列偶整数 $R,S$，分别比较 $R$ 和 $RS$、$S$ 和 $RS$。由 (1) 和公倍数表使用同一周期方差单位，各个固定测试的联合矩差趋零。周期场紧性和矩确定性由[周期图表](../../20261211-tangent-uniqueness/entropy/chart.md)及 (2) 保证。故整张单位周期场的律唯一。该稿 (1) 给出全格极限唯一，使用其允许的整体比例版本即可，最后由全格题面探针固定单位。这里取任意真实半径列时，周期边长可直接取最近偶数，图表的相对伸缩趋一。

反之若 C 成立，周期场同样选择唯一。下面核实在周期母图上可用[单半球稿](hemisphere.md)的联合极限论证，无需周期场具有连续旋转。沿两列发散周期边长，任意固定阶矩核在 $L^2$ 中收敛到同一核。事实上 (2) 和 Wick 给一致平方可积包络。离开对角，考虑距离 $\delta N$ 以上的有限个标记，给定各点半径 $\delta N/8$ 的小盒外部后条件独立，每枚磁腿期望至多 $C_\delta g_N$。将其中一点移动 $s\ll\delta N$ 格，条件均值变动至多
$$
                C_\delta g_N \big((1+s)/N\big)^\alpha
$$
对某个 $\alpha>0$。这是[位置互换稿 (2)](../swap.md)中先投到 $O(1+s)$ 缓冲再投到大盒的同一论证。具体地先对两枚自旋之差取小缓冲边界条件均值，范数至多 $C g_{1+s}$，其无限格远端磁系数为零。再用[有号图样投影](../../20261211-tangent-uniqueness/higher/signed.md)对大盒的任意边界，内侧核与全格相同。故分离核有统一连续模，分布收敛给其逐点收敛。这证明全矩强收敛。

取充分小固定 $\epsilon$，由[响应稿 (4)](response.md)的 Wick 和 Hermite 级数界，报告对标准高斯的密度在高斯二次范数中强收敛。因此[单半球稿 (5)–(9)](hemisphere.md)的低维截断输运适用。两边极限同律时联合极限是相等的两份报告。最后用该稿的两项混合互信息下半连续性与[切口恒等式 (5)](section.md)，就得 $\mathcal J\to0$。对任意 $R\to\infty$ 及任意相应 $k$ 均成立，所以第二条成立。第二条显然给出第三条。
