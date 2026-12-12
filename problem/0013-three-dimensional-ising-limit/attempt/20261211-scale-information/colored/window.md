# 最细一档可读时的三种极限

ising-c4-04，Lacia。固定 [有色判定](criterion.md) 的实际磁切线 $X$、$1<\beta=3-\alpha<2$ 与先验条件，再用 [块观测加强式 (1)](bound.md)。本页让分辨率和噪声同时变化，不假设二点为纯幂。

## 结论

记 $h_j=2^{-j}$，$\mathcal Q_j$ 为边长 $h_j$ 的标准半开二幂立方分划。设 $N$ 是独立中心高斯场，核 $|x-y|^{-\alpha}$。在最细分划 $\mathcal Q_J$ 上给出整张报告
$$
    \mathcal Y_J=\big((X+\sqrt{\tau_J}N)(\mathbf1_Q):Q\in\mathcal Q_J\big) .
$$
使用均方完备化的盒值。较粗的所有盒值可直接相加得到。令
$$
 V_j=h_j^{-6}E X(\mathbf1_{[0,h_j)^3})^2,\qquad
 C_j=h_j^3V_j,\quad d_j=h_j^{-3\beta}C_j^2,\quad
                       S_J=\sum_{j=1}^J d_j .                       \tag{1}
$$
$V_j$ 与 [判定式 (1)](criterion.md) 的平滑版可比。假设 $S_J\to\infty$，则有下列结论。

* 若 $\tau_J^3/S_J\to0$，则任意固定 $F\in L^2(X)$ 满足
  $\|E[F\mid\mathcal Y_J]-F\|_2\to0$。
* 若 $\tau_J^3/S_J\to\infty$，则任意固定 $F\in L^2(X)$ 满足
  $\|E[F\mid\mathcal Y_J]-EF\|_2\to0$。
* 若 $\tau_J^3\asymp S_J$，则任一固定紧支光滑实窗 $f$ 且 $E X(f)^2>0$，均有 $\liminf_J\|E[X(f)\mid\mathcal Y_J]\|_2>0$。另一方面，对于支在任意边长 $h$ 小盒内的 $|F|\le1$，有
  $$
     \limsup_J \| E[F\mid\mathcal Y_J]-E F\|_2\le C h^\eta
                            \qquad(0<h\le1),                       \tag{2}
  $$
  $\eta>0$。固定形状的非负平滑窗在充分小的固定宽度下，若以自身标准差定标，则平均条件方差的下极限至少为 $1/2$。

若 $C_j\asymp h_j^{p_\chi}$ 且 $\beta=2p_\chi/3$，(1) 给 $S_J\asymp J$，所以临界方差参数为 $J^{1/3}$ 量级。这里尚未断言临界比值有极限时整张试验等价于某一白报告。

## 给定信号后的三次读数

先设 $\tau_J^3\lesssim S_J$，略写 $\tau=\tau_J$。用 $X_j,N_j,Y_j$ 表示在 $\mathcal Q_j$ 每格上相应场的格平均，延拓为分片常数。令 $n_j=\tau E N_j(x)^2$，
$$
         T_j=-\frac{Y_j^3-3(V_j+n_j)Y_j}{V_j}.
$$
用 [正向恢复 (2)](../recover.md) 的奇投影证明，紧支光滑窗上有
$$
  -\frac{X_j^3-3V_jX_j}{V_j}(f)=c_j X(f)+R_j(f),\qquad
         0<c_*\le c_j\le C,\qquad \|R_j(f)\|_2\le C_f h_j^\delta . \tag{3}
$$
左式表示先取所写的分片常数多项式再与 $f$ 配对。具体地，在原格取单盒平均的远端磁系数为一，按 [三近一远下盖](../../20261211-tangent-uniqueness/transport/rigidity.md#真实单位下的响应差距)，扣掉三次投影后系数有严格正下界及统一上界。该论证只用正权总和为一、支在尺度盒内和方差与 $g_{h_jR}^2$ 可比。对每个固定 $j$，可选同一整数边长 $\lfloor h_jR\rfloor$ 的平移格盒来逼近固定测试所需的有限个连续盒，均方误差由边缘薄层体积和二点上盖趋零。可数个 $j$ 同时取系数子列。残差间协方差用 [局部读数 (2)](../../20261211-tangent-uniqueness/transport/local.md)，距离 $r\gg h_j$ 时上盖 $C r^{-2b}(h_j/r)^{2\delta}$，邻格用 $C V_j$，对固定有界域积分足够。将 $X_j(f)$ 换回 $X(f)$，测试的各格平均误差为 $O_f(h_j)$，均方费用同阶。这证明 (3)。场和噪声单位在本页可以依赖已知先验，讨论的是最优预测。

按噪声 Wick 次数，$T_j$ 除 (3) 外还有三项
$$
   -3\sqrt\tau\,(X_j^2-V_j)N_j/V_j,\qquad
   -3\tau X_j:N_j^2:/V_j,\qquad
   -\tau^{3/2}:N_j^3:/V_j .
$$
相距 $r$ 时分片常数场的二点上盖为 $C V_j\min(1,(h_j/r)^{2a})$，噪声二点上盖为 $C(h_j+r)^{-\alpha}$。跨档噪声二点也有后一上盖，其中 $h_j$ 换为较粗宽度。对近邻盒均由核在立方内积分得到，无需两点落在同一格。故 [正向稿 (2)–(3)](../recover.md) 的计算给前两项与 $f$ 配对后的二次范数上盖
$$
            C_f\sqrt{\tau}\, h_j^{\beta/2},\qquad
            C_f\tau h_j^{(3+2a-2\alpha)/2}.
$$
这里 $\beta<2<4a$，第一项积分没有对数。第三项的跨档协方差绝对值至多
$$
    C_f\tau^3 (d_jd_k)^{-1/2} 2^{-|j-k|(3\alpha-3)/2} .            \tag{4}
$$

设 $B_J=\sum_{j=1}^J c_j d_j\asymp S_J$，$Z_J(f)=B_J^{-1}\sum_{j=1}^J d_jT_j(f)$。由 (3) 残差的加权平均趋零。前两份混合项的加权平均也在二次范数下趋零。事实上由 $d_j\lesssim h_j^{3\alpha-3-4b}$ 和 $\tau^3\lesssim S_J$，其费用分别至多
$$
  C_f\sum_{j\le J}(d_j/S_J)^{5/6} h_j^{1-2b/3},
   \qquad
  C_f\sum_{j\le J}(d_j/S_J)^{2/3} h_j^{1/2+a-4b/3}.
$$
两个幂均严格正，逐项趋零后可用几何级数支配。第三项由 (4) 得到
$$
       Z_J(f)=X(f)+G_J(f)+o_{L^2}(1),\qquad
       G_J\text{ 独立于 }X,\qquad
       E G_J(f)^2\le C_f\tau_J^3/S_J.                               \tag{5}
$$
因此第一情形可直接预测 $X(f)$，对有界 Lipschitz 柱函数及其二次闭包同样成立。临界情形用 $Z_J(f)$ 作为 $\mathcal Y_J$ 上的一维投影方向，其与 $X(f)$ 的内积趋于 $E X(f)^2>0$ 而范数有界，得到所声称的正增益。

## 模拟有限分辨率的全部报告

对任一固定二幂 $s>0$，取 $N_R=\lfloor sR\rfloor$ 作格盒半宽。取固定二幂 $h_{j_0}\ge\max(1,s)$ 作最粗档，允许 $j_0<0$。使用 [帐篷报告 (3)–(5)](criterion.md) 在 $j_0\le j\le J$ 的截断，首档 $u_{j_0,l}=\varphi_{j_0,l}$，其余按原式。噪声按方差 $c_\beta\tau h_j^{3+\beta}$ 添加。这可模拟 $X(P_J f)$ 加噪，但 $P_J$ 是平滑算子，尚缺格胞内的误差。

对每个 $Q\in\mathcal Q_J$ 另给出
$$
             X(\mathbf1_Q-P_J\mathbf1_Q)
                         +\sqrt{c_\beta\tau}\,h_J^{(3+\beta)/2}\xi_Q ,
$$
使用全新独立噪声。其信号权重有界、支撑在固定倍格盒内、积分为零，因为 $P_J$ 保积分。对任意有限支撑的 $\mathcal Q_J$ 分片常数 $f$，用其格值相加，补得 $X(f-P_J f)$，相应噪声方差为 $c_\beta\tau h_J^\beta\|f\|_2^2$。且
$$
                  h_J^\beta\|f\|_2^2
                \le C\int |\widehat f(k)|^2 |k|^{-\beta}\,dk .     \tag{6}
$$
在 $[-\pi/h_J,\pi/h_J]^3$ 上，各维格胞 Fourier 因子除尺度常数外是绝对值至少 $2/\pi$ 的 sinc，余下格值的三角多项式按 Parseval 给 $\|f\|_2^2$ 的固定倍下盖，权 $|k|^{-\beta}\gtrsim h_J^\beta$。这证明 (6)。因此减小 $c_\beta$ 后，和截断帐篷报告合在一起能模拟原有限分辨率报告，有限组同时模拟后用鞅收敛。

## 过大噪声和临界噪声的反向上盖

先固定 $s,J$ 和有限报告组，按 [格胞平均 (6)–(8)](criterion.md) 回到实现该切线的原格，取 $R$ 充分大。$h=h_j$ 对应 $k=\lfloor Rh\rfloor$。当 $1<\beta<4/3$，用
$$
              e_k=A\tau^{-1/2} b_R g_k(k/R)^{(3-\beta)/2}
$$
代入 [加强式 (1)](bound.md)，$A$ 是固定常数。首档无零积分要求，宽度至少为 $N_R$。记 $C(s)=s^3 V(s)$，用边长 $s$ 的格平均方差。则 $N=N_R$ 时
$$
    e_N^2\lesssim \tau^{-1} C(s)s^{-\beta},\qquad
    D_N^2\lesssim \tau^{-3} C(s)\left(S_J+
                   \sum_{j_0\le j\le0}h_j^{-3\beta} C_j^2\right).   \tag{7}
$$
为此先固定 $s$ 和 $J$ 传到连续切线，再取 $J$ 增大。比较常数可对各 $s$ 统一，因 (1) 所用原格滑动界在所有宽度成立。

若 $4/3\le\beta<2$，取
$2(3-2a)/3<\beta'<4/3$。实际报告的强度可由
$$
          e'_k=A'\tau^{-1/2} b_R g_k
                     h_J^{(\beta'-\beta)/2}(k/R)^{(3-\beta')/2}
$$
上盖，因 $k/R\gtrsim h_J$。以 $\beta'$ 使用加强式。由 $C_j/C_J\le C(h_j/h_J)^{3-2a}$ 对 $j\le J$ 成立，
$$
           \sum_{j_0\le j\le J} h_j^{-3\beta'} C_j^2
                              \le C h_J^{-3\beta'} C_J^2 .
$$
故替代后的 $D_N^2\lesssim \tau^{-3} C(s) S_J$。当 $\tau^3\gtrsim S_J$ 时，
$$
   (e'_N)^2\lesssim C(s)s^{-\beta'} h_J^{\beta'-\beta} S_J^{-1/3}
         \lesssim C(s)s^{-\beta'} h_J^{\beta'-2(3-2a)/3}\to0 .      \tag{8}
$$
此处最后用 $C_J\gtrsim h_J^{3-2a}$。所以 $1<\beta<2$ 全范围内，只要 $\tau_J^3\gtrsim S_J$，在 $R\to\infty$ 后再送 $J\to\infty$，(7)–(8) 的 $e_N$ 或 $e'_N$ 都趋零，$D_N$ 的上极限至多
$$
                        C\sqrt{ C(s)\limsup_J(S_J/\tau_J^3)} .      \tag{9}
$$

若 $\tau_J^3/S_J\to\infty$，对任意固定大二幂 $s$，(9) 为零。条件在 $Q_{sR}$ 外的真自旋后，用加强式；去掉外部用相对混合。对固定紧支 $|F|\le1$，先在包含其支撑的半宽 $h$ 盒内按有限光滑柱函数逼近，照 [逆向稿 (9)–(10)](criterion.md) 的极限方向，得到
$$
         \limsup_J\|E[F\mid\mathcal Y_J]-E F\|_2\le C(h/s)^a .
$$
让 $s\to\infty$，再用二次稠密性处理任意 $F\in L^2(X)$。

临界情形取小二幂 $s$ 使 (9) 达到加强式的适用范围。以相同论证，对支在边长 $h\ll s$ 内的有界目标得到上盖
$C((h/s)^a+\sqrt{C(s)})$。$C(s)\lesssim s^{3-2b}$，取 $s\asymp\sqrt h$ 即得 (2)。对固定形状小窗以二次范数为一做截断，Wick 四阶界给一致尾部，故其条件均值的二次范数上极限随 $h\to0$ 趋零，证毕。
