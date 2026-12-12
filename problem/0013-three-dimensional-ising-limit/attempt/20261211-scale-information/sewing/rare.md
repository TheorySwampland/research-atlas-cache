# 稀到每个位置取固定虚角，仍读出真实面场

ising-04，Lacia。采用[平面正星](plane.md)、[多标号 (1)](marker.md)和各自的同题候选前提。原格为三维最近邻、单位耦合、精确临界、零场、无限体积自由态。上一批的 $N c_H^2$ 为固定正数或趋于无穷。本页允许该量快速趋零，尤其取 $N c_H$ 趋于固定正数。这样每个有星位置的格场角度可以完全固定。只需要读[交叉谱](twist.md#一条切缝)中所有旋向取正的一枚系数。

## 缩到一项

按[键镜表](plane.md#在两半格分别加星)取 $R\le S,\ H=\lceil e^S\rceil$，每次在整张表只用一枚固定非负模板 $f$。此处取
$$
               n=\big\lfloor\sqrt{\xi/c_H}\big\rfloor,\qquad
            N=n^2,\qquad 0<\xi<\infty .
$$
大块边长仍为 $S$ 个小方片，两类位置各占份额 $c_R,c_S$，按整块取整，取有类位置的集合为 $I$。两类正星在键镜各自一边，$E_*$ 表加星后期望，$\Theta$ 为键镜反射，$Y_i=\sigma_{x_i}-\sigma_{\Theta x_i}$，$a_0=1-G(e_1)$。$c_\beta=\sqrt{e^{4\beta_c}-1}/2$。定义
$$
           B_{R,S}(f,\xi)=E_*\prod_{i\in I}(1+\mathrm i c_\beta Y_i)
                         =2^{|I|}\nu_I(\text{全正}).
$$
$\nu_I$ 是[键镜稿 (1)](twist.md#一条切缝)在 $I$ 上的原有号表，不另加公平号。沿 $X_R\Rightarrow Z_1,\ X_S\Rightarrow Z_2,\ X_H\Rightarrow X$ 的任一联合子列，记
$$
        d_f=L_{Z_1}(f)-L_{Z_2}(f),\qquad
            T=X_\Sigma(\mathbf1_{(0,1)^2}),\qquad
               \phi_X(z)=E_X e^{\mathrm i zT}.
$$
则
$$
 \boxed{\qquad
      B_{R,S}(f,\xi)\longrightarrow
                      \phi_X(\xi c_\beta a_0 d_f) .
       \qquad}                                                      \tag{1}
$$
因此有
$$
 \boxed{\quad
        \text{完整 C}\quad\Longleftrightarrow\quad
        \forall f,\ \forall \xi\in\mathbb Q_{>0},\quad
           \lim_{R\to\infty}\inf_{S\ge R} B_{R,S}(f,\xi)\ge0 .
       \quad}                                                       \tag{2}
$$
$f$ 只取[固定枚举表](dimer.md#几何)，可限 $S\ge R^2$。正向时全极限为一。反向用 01 的[有限二点能量测度 (1)](../../20261211-c4-01-dilation-order/terminal/measure.md#陈述)，保留它的严格 Rayleigh、完整盒 Harnack 等候选输入。正面积窗的二点能量有限，因为滑动上幂 $2b<2$。故 $\phi_X$ 的正首根存在且单纯。单位相差正常数只会换根的位置。若 C 失败，按[双格距稿的选列](comparison.md#回到-c)可取一组固定 $f,Z_1,Z_2,X$ 使 $d_f\ne0$。$\phi_X$ 在首根后有一段严格负区间，某个固定正有理 $\xi$ 即给 (2) 的反测。若不用首根单纯性，只须把 (2) 的非负改为对每个固定**实** $\xi>0$ 严格正，按[正面积窗有实根](spectrum.md#面正窗的实零点)即可。

## 实改图与固定虚场

令 $\rho=e^{-2\beta_c}$，$\theta=\tfrac12\arccos\rho\in(0,\pi/4)$。对每个 $s,s'\in\{\pm1\}$ 恰有
$$
       e^{\beta_c ss'}[1+\mathrm i c_\beta(s-s')]
                         = e^{\beta_c}e^{\mathrm i\theta(s-s')}.
$$
同号时两侧相同，异号时用 $\rho(1\pm2\mathrm i c_\beta)=e^{\pm2\mathrm i\theta}$。因此若将改图中正好这些 $|I|$ 条跨镜原键删去，期望记为 $E_0'$，则
$$
       B_{R,S}=
       \frac{E_0'\exp(\mathrm i\theta\sum_{i\in I}Y_i)}
             {E_0'\exp(\beta_c\sum_{i\in I}
                                 [\sigma_{x_i}\sigma_{\Theta x_i}-1])}.
                                                                    \tag{3}
$$
分母严格正，可很小，(2) 用的是整个比值。没有删除其余跨镜键。由于两侧星表不同，(3) 的分子一般不是一份反射平方。用以下无接触项的展开，才无需逐个控制两个小量。

## 没有同站重复的整函数

更一般地，只要求
$$
           S^8\le n,\qquad N c_H^2\le S^M
$$
其中 $M$ 固定。令
$$
          F_N(z)=E_*\prod_{i\in I}
                      \left(1+\frac{z Y_i}{N c_H}\right)
                =\sum_{j\ge0} f_{N,2j} z^{2j}.
$$
因整体翻号只留偶次。无论 $N c_H$ 是大是小，均有
$$
 \boxed{\begin{aligned}
    |f_{N,2j}|&\le C^j/(2^j j!),\\
        F_N(z)&\longrightarrow E_X e^{z a_0 d_f T}
                        \quad\text{在任意复紧盘上一致}.
 \end{aligned}}                                                     \tag{4}
$$
此处系数上盖对全阶成立。对 $N$ 变化的项不需一致的高阶格极限。令 $z=\mathrm i c_\beta N c_H$ 即得 (1)。

### 全阶上盖

记 $Z_i=\sigma_{x_i}+\sigma_{\Theta x_i}$。对不同位置的乘积，用 GKS 先将 $Y_i$ 的系数换成绝对值，再按正键零场 Wick 上盖，
$$
    |f_{N,2j}|\le\frac{1}{2^j j!}
       \left[\frac1{N^2 c_H^2}
                \sum_{i\ne l,\ i,l\in I} E_* Z_i Z_l\right]^j .    \tag{5}
$$
在每一对中仍然保持 $i\ne l$，只将不同对间的互异条件丢去。用[平面两标号 (2)](sheet.md#陈述)，每处 $Z_i$ 的加星归一磁荷至多 $C/c_{L_i}$，见[固定密度稿 (4)](density.md#算出无星位置的贡献)。这些上盖除以 $N$ 在大块内散布有统一密度上盖。最小距离 $D\asymp H/n$ 对 $H$ 仍有固定正幂下界。原宏观距离为 $r\ge c/n$，散布后为 $\widetilde r\le r+CS/n$，有
$$
                          r^{-2b}\le C\widetilde r^{-2b'}
$$
其中 $b'=(1+b)/2<1$。若 $r<S/n$，用 $n^{b'-b}\ge S^{b'}$，因 $b<3/4$ 且 $n\ge S^8$。另一种情形直接成立。故 (5) 方括号有统一上盖。若允许同一站反复出现，则 $1/(N c_H^2)$ 的同站项在 (1) 的密度下已经发散。

### 每个固定系数

写 $F_i$ 为本胞归一星权，$q_i=\ell(F_iY_i)$。对有序互异的 $k$ 个位置，依[多标号式 (1)](marker.md#结论)把乘积期望换成
$$
                  \left(\prod_{a=1}^k q_{i_a}\right)
                         E\prod_{a=1}^k\sigma_{x_{i_a}} .
$$
总误差除以 $(N c_H)^k$ 后仍指数小，由[平面最近距离和 (3)](noise.md#先划开读数表的重复位置)，其中的 $N^k g_H^k$ 正好抵消该单位。只对固定 $k$ 作此替换。由[星荷 (4)](dimer.md#星心与邻站的首磁荷)及份额取整，
$$
            N^{-1}\sum_{i\in I}q_i\delta_{p_i}
                         \longrightarrow a_0 d_f\,d^2p
                          \quad\text{在单位方片上}.
$$
取总变差后的质量仍可如上散布。误差为每个有效位置 $O(1)$ 的那一项，按 $|I|/N\to0$ 消失。

在各位置宏观互距至少 $\epsilon>0$ 时，原 $k$ 点矩除以 $c_H^k$ 沿所取列一致收敛到面上的相应矩核。说明所需的连续模。给各站半宽 $c\epsilon H$ 的互离格盒，条件到各盒外，普通单站投影至多 $C_\epsilon g_H$，一格差至多 $C_\epsilon g_H/H$，见[梯度 (2)](../../20261211-tangent-uniqueness/rigidity/subgaussian.md#条件磁化的一格梯度)。因而换一格的归一矩差至多 $C_{\epsilon,k}/H$，这个估计也用于移动到邻近体点。有限网和已知的体窗混合矩收敛确定唯一连续核，磨光再去极限即为面迹的分离点矩核。

若任两位置距离小于 $\epsilon$，以 Wick 按配对上盖，再把质量散开。每对只用一份 $\widetilde r^{-2b'}$，所有配对点互不重复，在平面乘积中可积。发生碰撞的两枚标号即使不在同一配对内，仍可把事件扩大为散布后有距离至多 $\epsilon+CS/n$ 的一对，按支配收敛趋零。面迹本身也没有碰撞质量，按相同的 Wick 核上盖即可。因此
$$
             f_{N,k}\ \longrightarrow\
                    (a_0 d_f)^k E_X T^k/k!
                                    \qquad(k\ {\rm 固定偶数}).
$$
与 (5) 合用即得 (4)。

## 任意旋向表

(1) 在同一密度下仍可让每个有类位置取预定的旋向 $\tau_i=\pm1$。此时把 $Y_i$ 换成 $\tau_iY_i$，设 $N^{-1}\sum_{i\in I}\tau_i q_i\delta_{p_i}$ 弱趋于 $h(p)d^2p$。由上述总变差散布总能抽出这种子列，$h$ 有界。则
$$
            2^{|I|}\nu_I(\tau)
                        \ \longrightarrow\
                   E_X e^{\mathrm i c_\beta \xi X_\Sigma(h)} .
$$
这也说明 (2) 要保留指定旋向。任意旋向可将两类的相反符号改成同号，即使同一条切线也可能落在负区间。单凭平面投影为正算子、星点稀疏或每格交叉配对的普遍非负性无法完成该比较。
