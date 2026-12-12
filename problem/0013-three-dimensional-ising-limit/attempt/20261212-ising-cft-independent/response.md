# 变温内盒的一枚热键

沿用[有序外键 (1)](transport.md)，$r\le R$ 充分大，外部增键，两端均在外部。继续以 t16w [临界热差 (1)](../20261211-conformal-locality/thermal-seam/thermal.md)为额外候选输入。在任意 $|J-\beta_c|\le B/\mathcal T_R$ 的完整盒中，
$$
 \boxed{\quad
    c p_r B_r\le\Delta E A_e\le C p_r B_r,\qquad
    A_e=\sigma_z\sigma_{z+e_i},\quad z\in Q_{\rho r}(o) .
          \quad}
 \tag{1}
$$
$\rho<1$ 固定。推论是[单胞 (2)](cell.md)的中心偏导下界在**已改温**的局部剖面仍成立，无须周期排列，也不要求中心之外处于临界值。只用 (1) 在中心盒求和及该页行列式公式即可。

## 线性插回临界内盒

先做单外键导数，先令 $r\le\delta R$，$z=o$。在 $Q_{r/2}(o)$ 内线性插值
$$
           J_f(v)=J_f+v(\beta_c-J_f),\qquad 0\le v\le1 ,
$$
只改两端都在其内的键。以 $E_v$ 表相应期望，$\Delta$ 为外键 $\sigma_x\sigma_y$ 导数。令 $a,b=o\pm\lfloor r/8\rfloor e_1$，
$$
    b(v)=\Delta E_v(\sigma_a\sigma_b)/q_r,\qquad
    k(v)=\Delta E_v A_e/p_r .
$$
这里 $b$ 作格点名时不带括号。各导数先在有限图上取，外键强度可为零。下证
$$
    |b'(v)|+|k'(v)|\le C B
                    (\mathcal T_r/\mathcal T_R)b(v).
 \tag{2}
$$

令 $D^0=D-E_v D$。对移动键 $f$，相应二阶混合导数为
$$
    \partial_{J_f}\Delta E_v D
                 =\Delta E_v[D^0 A_f^0] .
 \tag{3}
$$
右边取 $\Delta$ 时两个中心常数已冻结，直接展开即得。先估计 $D=\sigma_a\sigma_b$ 的情形。令 $u$ 是 $f$ 到 $\{a,b\}$ 的距离与一的最大值。近端磁标与热键可在各自半径 $c u$ 的不交盒投影，得到上确界 $C g_u$、$C p_u$，用[单键振荡 (1)](variation.md)。远端磁标在半径 $c r$ 的盒投影，代价 $C g_r$。若 $u$ 有界，近端与热键直接一起留在格上，按有界成本计。$D$ 自身的均值至多 $C q_r$，所以由[外键总变差 (1)](transport.md)，
$$
            |\Delta E_v[D^0 A_f^0]|\le C b(v)g_r g_u p_u .
$$
投影后的各函数只读严格内区的格面或近端，且不含外键参数。由 $3-\beta-d>0$，在二幂壳上 $\sum_{u\le r} u^3 g_u p_u\le C g_r\mathcal T_r$，得 (2) 第一项。

其次取 $D=A_e$，$u=1\vee\operatorname{dist}_\infty(e,f)$。由[单键稿末节](variation.md#可直接使用的形式)，在固定比例 $r$ 的一枚共同格面投影后，乘积的振荡至多 $C p_u^2 q_r/q_u$。因 $\Delta E_v 1=0$ 可先减去一个常数。两键相隔固定比例 $r$ 时，只须分别投影到各自的分离小盒。故
$$
           |\Delta E_v[A_e^0 A_f^0]|
                               \le C b(v)p_u^2 q_r/q_u .
$$
[单键稿 (4)](variation.md)求和得 (2) 第二项。所有常数在 $\delta$ 再减小前均已固定。

## 相对下盖

(2) 先给 $b(v)\asymp b(0)$，含全为零的情形。$v=1$ 时 $Q_{r/2}$ 恢复临界，必要时少取一层。此时才用 t16w 的临界结论。该盒中的标准分离二点与 $a,b$ 可比，由[有序外键 (1)](transport.md)，所以
$$
            c b(1)\le k(1)\le C b(1).
$$
再由 (2) 得 $|k(0)-k(1)|\le C'B\delta^{3-d} b(1)$。取 $\delta$ 使常数至多 $c/2$ 即证 (1)。一般中心和一般 $r\le R$，改用以 $z$ 为心、半径为原 $r$ 的充分小固定比例的盒，标准二点用分离构形比较。正组合和有序外键差沿路逐项积分即可。

## 一个局部改温的稳定性结论

若一枚分离尺度为 $r$ 的磁对与外部有序差保持原来缓冲，盒内改温支在严格内区且幅度至多 $B'/\mathcal T_R$，中间态满足相同总上界，则该二点差有相对变化 $O(B'\mathcal T_r/\mathcal T_R)$，任选内区短键的热差也有相同相对变化。证明沿用 (2)–(3)，第二种情形用已证 (1) 把 $b(v)$ 换成该键的归一化热差。常数可依赖固定内区与分离比例。外键差为零时两端同为零。此项没有对边界层内发生的更改给出相对上盖。
