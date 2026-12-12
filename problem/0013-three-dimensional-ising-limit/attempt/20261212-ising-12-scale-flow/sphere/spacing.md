# 相隔热参数的交叉上盖

Lacia，ising-12。沿用[混合上盖 (1)–(4)](mixed.md)及候选输入，涉及共同正下界时另用[真实长度下盖 (1)](lower.md)。固定三维最近邻单位键临界零场无限体积自由态的实际磁切线 $X$。以下常数可对全部切线共用。

## 从有界解析收缩去掉对数损失

用 $v_s(y)=e^{iy\kappa}u_{s+iy}/o_s(y/s)$，$y$ 实。则
$$
 \boxed{\qquad
    |\mathcal D(s,t)|\le \frac C{\max(s,t)},\qquad
    \frac{2|A(s,t)|}{\sqrt{g(s)g(t)}}\le\frac C{\max(s,t)} .
       \qquad}                                                     \tag{1}
$$
这里 $A(s,t)=\Re\langle\Lambda u_s,\Lambda u_t\rangle$，$\mathcal D$ 用混合稿 (2)。故混合稿 (4) 的右端可与 $C/(h(s,t)\max(s,t))$ 取较小值。

先列两个一致估计，
$$
  \|\kappa u_s\|\le C\sqrt{g(s)}/s,\qquad
    \sup_{|y|\le s}\|\partial_y^j v_s(y)\|\le C_j s^{-j}
                         \qquad(j=1,2).                            \tag{2}
$$
依[长度换元](lower.md#只传递分隔配对)，把整枚 $X$ 重定单位可令 $s=1$，外函数的共同正标量由分子消去。对于 $|y|\le1$，$e^{iy\kappa}u_{1+iy}$ 在稍大的复邻域有一致范数上盖，由[纤维稿的长度指数域](../cone/fiber.md#固定一个动量的收缩)中的固定正余量和共同磁谱上盖。该稿同时给 $\|e^{\kappa/2}u_1\|\le C$，故有第一式。对于 $o_1$，实边模平方 $g(1+y^2)$ 在该实段有共同正下界及各固定阶导数上盖，整个实轴对数增长 $O(1+\log(1+|y|))$。于是 $\log o_1$ 的相位在该段亦有前两阶导数的共同上盖。具体在外函数的共轭 Poisson 积分中对近段乘光滑截断，把导数移到光滑窗和对数模上并扣除主值点，远段求导核后为 $O((1+|y|)^{-2})$ 或更快。得 (2)。用首式把 $\kappa$ 放到较大参数的一槽，即得 (1) 第二式。

设 $s\le t$。对
$$
    \pi\mathcal D(s,t)=
       \int_{\mathbb R}\Re\langle v_s(y)-v_s(0),v_t(y)-v_t(0)\rangle
                                       \frac{dy}{y^2}
$$
在 $|y|\le s$ 用两份 Lipschitz 界得到 $O(1/t)$，在 $|y|>t$ 用范数一得到 $O(1/t)$。在中间段把第二槽减去 $y v_t'(0)$，余项由 (2) 为 $O(y^2/t^2)$，积分代价仍为 $O(1/t)$。剩余线性项需要
$$
           \left\|\int_{s<|y|<t} v_s(y)\frac{dy}{y}\right\|\le2\pi .
$$
确实在下半圆环对 $v_s(z)/z$ 取围道。两个半圆弧各自的代价至多 $\pi$，直边由边值连续性读取。常向量项因奇性积分为零。再乘 $\|v_t'(0)\|\le C/t$ 即证 (1)。若直接把中间段绝对积分，会多付 $\log(t/s)$。

## 稀疏参数的最小特征值

取任意有限或可数递增表 $s_i$，相邻倍率至少 $L>1$。置
$$
       D_{ij}=\sqrt{s_i s_j}\mathcal D(s_i,s_j),\qquad
       T_{ij}=\frac{2\sqrt{s_i s_j}A(s_i,s_j)}
                            {\sqrt{g(s_i)g(s_j)}} .
$$
对每个有限支撑实向量 $c$，
$$
 \boxed{\begin{aligned}
      \left|\langle c,Dc\rangle-\sum_i R_X(s_i)c_i^2\right|
                          &\le \frac{2C}{\sqrt L-1}\|c\|^2,\\
      \left|\langle c,Tc\rangle-\sum_i q_X(s_i)c_i^2\right|
                          &\le \frac{2C}{\sqrt L-1}\|c\|^2 .
 \end{aligned}}                                                     \tag{3}
$$
由 (1) 的非对角行和即可。$R_X,q_X$ 有共同上盖，所以两份矩阵都给二次序列上的有界正算子。取充分大的共同 $L$，第二行使 $T\ge q_* I/2$。特别在任意多份间隔足够大的原格高差分读数上，[混合式 (3)](mixed.md#两份阶数和同一分隔面)所给的真实长度部分不能退化。第一行在 $R_X(s_i)\ge\epsilon>0$ 的各尺度上取 $L=L(\epsilon)$，同样给 $D\ge\epsilon I/2$。未从有限表的严格正定推断整条无穷表的统一缺口。

## 改变共同长度单位

若另采用 02 [截锥强预解连续 (1)](../../20261211-ising-c4-02-entropy/infinite/cone.md)和该页额外的偶局域投影严格幂等输入，则 $A_X(s,t)$ 与 $\mathcal D_X(s,t)$ 随 $X$ 和正参数连续。具体地，给内部单磁热波张量一枚共同的单位外窗 $\chi(b,k)$，光向动量支在内紧正段，横动量有界。所得物理波随切线强收敛，可先用紧正质量窗截断，使其为共同 Schwartz 磁波，质量两尾用[单磁谱 (1)](../../20261211-conformal-locality/light/scalar.md#磁质量)及 Gaussian 上盖。强预解连续性给截断的 $\Lambda$ 作用收敛，(2) 的第一式给共同尾。故 $A$ 连续。$B(s,t)$ 的二点和外函数部分由 (2) 所用实边导数估计、质量弱收敛和共同尾支配，故 $\mathcal D$ 也连续。

于是对每份与固定点集分离的紧切线集 $K$，由[严格性 (1)](strict.md#结论)有
$\inf_{X\in K}R_X(1)>0$。在任意切线上，凡 $X^{(1/\sqrt{s_i})}\in K$ 的稀疏表，(3) 第一行都可取同一正下盖。对固定有限张正参数表，此连续性和 t16w [无零长度磁高斯组合](../../20261211-conformal-locality/midpoint/mass.md#单个快速衰减磁向量)也给[真实长度下盖 (3)](lower.md#加强到有限张表)的另一证明。[原证明](lower.md)只在可能退化的列上传递分隔配对，无须完整强预解连续性。

## 无穷回归测度上的整列消去

另采用 02 [端点平衡 (4)–(7)](../../20261211-ising-c4-02-entropy/balance/return.md#正性和较弱的端点条件)的回归测度输入和上节连续性。若完整 C 失败，可取支在非固定部分的非零不变 Radon 测度 $m$，其总量可以无穷。下文只要求在 $S:X\mapsto X^{(e)}$ 下不变，不取连续流平均。

取非零实函数 $a\in L^2(m)$。记 $s_n=e^{2n}$，$a_n(X)=a(S^{-n}X)$，定义实矩阵
$$
      T_{ij}=\int a_i(X)a_j(X)\sqrt{s_i s_j}
                  \,\mathcal D_X(s_i,s_j)\,dm(X),\qquad i,j\in\mathbb Z .
$$
则存在非负的实解析圆周函数 $w$，只有有限个零点，且对每个 $c\in\ell^2(\mathbb Z)$，
$$
   \boxed{\qquad
     \langle c,Tc\rangle=\int_{-\pi}^\pi w(\theta)
            \left|\sum_n c_n e^{in\theta}\right|^2\frac{d\theta}{2\pi},
       \qquad \ker T=0 .
    \qquad}                                                        \tag{4}
$$
左边对无限列按有限支撑截断取极限。不是对无穷总量的测度直接积分常数。

确实同时放大两个热参数 $e^{2k}$，以 $1/e^k$ 变长度单位，在[混合稿 (2)](mixed.md#共同的实边参数)将实边参数也乘 $e^{2k}$，即有
$$
   \sqrt{s_{i+k}s_{j+k}}\,\mathcal D_X(s_{i+k},s_{j+k})
          =\sqrt{s_i s_j}\,\mathcal D_{S^{-k}X}(s_i,s_j).
$$
故 $T_{i+k,j+k}=T_{ij}$。有限子表由 Gram 式正半定。由 (1) 和 Cauchy，
$$
    |T_{0j}|\le C\|a\|_2^2 e^{-|j|},\qquad
    T_{00}=\int a(X)^2R_X(1)\,dm(X)>0 .
$$
末项由单纤维严格性，且有界乘平方可积权保证有限。于是 $w(\theta)=\sum_j T_{0j}e^{ij\theta}$ 在 $|\Im\theta|<1$ 全纯。对三角多项式平方非负，故在实圈非负。非零解析函数在实圈只有有限个零点，得到 (4)。特别，即使不同尺度的系数有正有负，任何非零平方可和滤波也不能把这个平均缺口全部消掉。若要从原格上的消去推出 C，需要先对每个固定有限表完成[交叉极限 (3)](mixed.md#两份阶数和同一分隔面)，再作加权平均及无穷表极限。本稿未证明这种消去。
