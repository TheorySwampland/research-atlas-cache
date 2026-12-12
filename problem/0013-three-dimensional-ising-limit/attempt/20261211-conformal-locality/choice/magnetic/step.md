# 从坐标镜面到轴向的逐格热增量

沿用[严格斜率](strict.md)、[频带稿](band.md)及[密度稿](density.md)的记号。写 $\Delta_i f(x)=f(x+e_i)-f(x)$，$R=|x|$ 取欧氏距离。对 $R$ 充分大，$x_i\ge0$，有

$$
       \boxed{\quad
      c\frac{1+x_i}{R^2}\frac{q_R}{p_R}
         \ \le\ \Delta_i A(x)\
         \le C\frac{1+x_i}{R^2}\frac{q_R}{p_R}.
       \quad}                                                       \tag{1}
$$

在真实弱正场中，当 $R/s$ 充分小时，还有相对幂误差

$$
       \boxed{\quad
       \begin{aligned}
       \Delta_i(Q_H-G)(x)&=
                    e(H)\Delta_i A(x)\,[1+O((R/s)^\eta)],\\
       -\Delta_i B_H(x)&=
                    k_H\Delta_i A(x)\,[1+O((R/s)^\eta)] .
       \end{aligned}
        \quad}                                                      \tag{2}
$$

特别是接近坐标镜面的 $x_i=0$ 仍是相对余项。这里 $\eta>0$ 可小于此前各稿的指数。

## 全阶格差分

设
$$
             U=\frac{Q_H-G}{e(H)}
          \qquad\text{或}\qquad
             U=\frac{1-B_H}{k_H}.
$$
对坐标前差分的任意非空乘积 $\Delta^\alpha$，$j=|\alpha|\ge1$，有

$$
 \begin{aligned}
        |\Delta^\alpha A(x)|&\le C_j R^{-j} A_*(R),\\
        |\Delta^\alpha(U-A)(x)|&\le
                        C_j R^{-j} A_*(R)(R/s)^\eta,\quad R\le s .
 \end{aligned}                                                       \tag{3}
$$

第一式只要求 $R\ge1$。用[热核的正谱表示 (2)](band.md)，$A$ 作正阶差分后的 Fourier 乘子在忽略符号后是 $N(k)$ 乘 $\prod_i(e^{ik_i}-1)^{\alpha_i}$。这在零点也绝对可积，因为 $A_*(l)\lesssim l^{1-\delta}$，取 $j=1$ 仍足够。两种 $U$ 有相同形式，分别以 $e(H)^{-1}(\widehat G-\widehat\Gamma_H)$ 和 $k_H^{-1}\Pi_H$ 代替 $N$，均为非负，积分总量分别为 $m^2/e(H)$ 和 $1/k_H$，同阶于 $A_*(s)$。

按 $|k|\asymp1/l$ 作平滑二幂分割，最外截断取环面周期光滑函数，$l\ge1$。由[谱全阶界 (1)](density.md)，第一式的每环费用至多

$$
               C_{j,n} l^{-j} A_*(l) (1+R/l)^{-n} .                 \tag{4}
$$

确实，把 $n$ 阶动量导数移到光滑截断及乘子上，每阶至多多付 $C l$，用 $|x_i|\gtrsim R$ 的一轴积分分部。大 $l$ 时直接用零阶。将 (4) 对 $l\le R$ 用大 $n$ 求和，对 $l\ge R$ 用[滑动幂上界](band.md)的 $A_*(l)\lesssim A_*(R)(l/R)^{1-\delta}$ 求和，得 (3) 第一式。

第二式只在 $l\le c s$ 上用 [密度稿 (1)](density.md)，使 (4) 多乘 $(l/s)^{\eta_0}$。将 $\eta_0$ 缩小至 $\eta<\delta$ 即仍能求和，得所需量级。剩余的 $|k|\lesssim1/s$，$U$ 直接按总谱质量得上盖 $C s^{-j} A_*(s)$，$A$ 按 (4) 亦同。此量至多 $C R^{-j} A_*(R)(R/s)^\delta$。

## 方向不贴镜面

沿任意发散 $R$ 取[严格斜率稿](strict.md)的收敛子列。对固定 $j$，由 (3) 的第 $j,j+1$ 阶差分界，按格距 $1/R$ 插值得到

$$
       \frac{R^j}{A_*(R)}
               \Delta^\alpha A(\lfloor Rv\rfloor)
                    \longrightarrow \partial^\alpha a(v)
$$

在任意穿孔紧集上一致。事实上任一插值极限连续，用分部求和即知其分布等于右侧。于 $|v|=1,\ v_i\ge c_0>0$ 时 $\partial_i a(v)=v_i a'(1)$ 有共同正下界。对子列反证就得到这部分的 (1)，再用 (3) 第一阶误差给出 (2)。

## 方向贴近镜面

在 $|v|=1,\ v_i=0$ 时 $\partial_{ii}a(v)=a'(1)$。由[严格斜率](strict.md)与导数紧性，在 $1-c_0\le |v|\le1+c_0$，$|v_i|\le 2c_0$ 的位置，取固定 $c_0$ 充分小，即有统一正下界。令 $x_0=x-x_ie_i$，若 $0\le x_i\le c_0 R$，则对 $0\le l\le x_i$，

$$
       A(x_0+(l+1)e_i)+A(x_0+(l-1)e_i)-2A(x_0+l e_i)
                                      \asymp R^{-2} A_*(R).
$$

在 $l=0$ 这恰为 $2\Delta_i A(x_0)$，由格反射对称。将 $1\le l\le x_i$ 的二阶式相加即得 (1)。对 $U-A$ 也有同一反射对称，应用 (3) 第二阶后同样相加，误差至多 $C(1+x_i)R^{-2}A_*(R)(R/s)^\eta$。用 (1) 除去主项即证 (2)。

## 直接的比较

例如取 $R\le R'\le2R$ 的两正整数，沿轴相加后有

$$
          A(R'e_1)-A(Re_1)\asymp
                    \frac{R'-R}{R}\frac{q_R}{p_R} .
$$

每一步都在同一坐标方向，故对 (2) 相加仍有相对误差 $O((R/s)^\eta)$，不损失 $(R'-R)/R$ 的倒数。本式给全宽严格单调及变化的真实量级。不同倍率下的无量纲变化系数尚未证明收敛。
