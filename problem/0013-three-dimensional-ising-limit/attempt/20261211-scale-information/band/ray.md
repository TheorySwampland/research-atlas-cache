# 时间频率沿射线可由奇数点恢复

ising-04，Lacia。沿用 [时间 Fourier 截面 (1)](merge.md) 的模型与记号。这里只用面迹、半群、谱锥和固定窗的次高斯，不用磁荷。对任一分离的二维窗组 $\mathbf f=(f_1,\ldots,f_n)$，令 $\mathbf m\in\mathbb R^n$，$\sum_i m_i=0$。沿实射线取
$$
                 F_Z(z)=\mathcal P_Z(z\mathbf m;\mathbf f),
                            \qquad z>0.
$$
则 $F_Z$ 在 $\Re z>0$ 有全纯延拓，对每个 $a>0$ 满足
$$
                |F_Z(z)|\le C_a(1+|z|)^{n/2}
                             \qquad(\Re z\ge a).                    \tag{1}
$$
特别地，对任意 $h>0$，
$$
 \boxed{\qquad
       F_X\big((2j+1)h\big)=F_Y\big((2j+1)h\big)
              \quad(j=0,1,\ldots)
        \quad\Longrightarrow\quad
       F_X(z)=F_Y(z)\quad(z>0).
       \qquad}                                                       \tag{2}
$$
一般的有限宽全纯管本身不足以给出 (2)。

## 截断后保留横向频率

各 $\widehat f_i$ 的紧支撑稍扩成紧集 $K_i$，仍保留分离。选 $b_i$ 为二维 Schwartz 函数，$\widehat b_i$ 支在 $K_i$，在原支撑附近为一。以 $T_L(w)$ 表复数向半径 $L\ge1$ 闭圆盘的最近点投影，定义面函数
$$
    G_{i,L}=\int b_i(y)\,\tau_y T_L\big(Z_0(f_i)\big)\,dy,
$$
$\tau_y$ 把 $f_i(x)$ 替为 $f_i(x-y)$。记 $G_{i,\infty}=Z_0(f_i)$，即同式去掉截断。于是
$$
    \|G_{i,L}\|_\infty\le C L,\qquad
    \|G_{i,L}-G_{i,\infty}\|_p\le C_p e^{-c_p L^2}
                            \qquad(1\le p<\infty).                 \tag{3}
$$
前式仅对有限 $L$。后式由面磁读数的实部、虚部各用次高斯和 Minkowski 得出，次高斯可直接对绝对值窗用 Wick。$G_{i,L}(t)$ 表将其放到时间 $t$。

任意子组在任意时间的乘积的横向平移谱都落在子组 $K_i$ 之和或按统一约定的相反数内。为核对，用 Schwartz 权 $\alpha(v)$ 同时平移该子组并积分。对所有 $b_i$ 的变量作换元后，核为 $\int\alpha(v)\prod_i b_i(y_i-v)\,dv$，其 Fourier 变换为 $\widehat\alpha(\sum q_i)\prod_i\widehat b_i(q_i)$。若前一因子在支撑和附近为零，得到零向量。用 (3) 及 Hölder，Fubini 对每个固定阶范数都合法。条件到任一时间面与横向平移交换，所以同一谱结论传给条件期望。

令 $F_{Z,L}(z)$ 为时间积分中各槽相应换为 $G_{i,L}(t_i)$ 后在实 $z$ 上的值。按 [时间空隙估计](merge.md#时间方向的-fourier-截面) 在最大隙切开，所有真子组横向频率离零至少 $d>0$。逐槽替换用 (3) 可得
$$
          \sup_{z>0}|F_{Z,L}(z)-F_Z(z)|\le C e^{-c L^2}.            \tag{4}
$$
这里有同一份相对时间的指数可积上盖乘截断误差。

## 时间排序给出预解算子

固定一份时间排序 $\pi$，把法向时间改成有序的相邻间隔 $u_j\ge0$。因原来固定 $t_1=0$，Jacobian 为一。令 $I_j$ 为第 $j$ 个间隔以后的槽组，$M_j=\sum_{i\in I_j}m_i$，则相位为
$\exp(i z\sum_{j=1}^{n-1}M_j u_j)$。
令 $D$ 为 [锐时间转移](../../20261211-tangent-uniqueness/fk/sharp.md#时间转移) 的非负自伴生成元，$\Omega=1$，$A_i$ 为乘以 $G_{i,L}$。时间排序的期望等于
$$
   \langle\Omega,A_{\pi(1)}e^{-u_1D} A_{\pi(2)}
                   e^{-u_2D}\cdots e^{-u_{n-1}D}A_{\pi(n)}\Omega\rangle .
$$
内积对右变量线性。可在每个 $e^{-u_jD}$ 后插入 $Q=\mathbf1_{[d,\infty)}(D)$，因为右侧子组的乘积条件到该组最早面，横向谱距零至少 $d$，再用 [谱锥 (1)](../../20261211-tangent-uniqueness/fk/single.md)。由右向左插入，先前被插入的投影都没有改变右组向量。

有限 $L$ 时各 $A_i$ 有界，实轴间隔积分因 $e^{-d u_j}$ 绝对收敛，故可将每个 $e^{-u_jD}Q$ 与其相位一并积分，得到
$$
             (D-i z M_j)^{-1}Q .
$$
$M_j=0$ 时只在 $Q$ 上取逆，范数至多 $d^{-1}$。其余情形在 $\Re z>0$ 全纯，范数至多 $1/(|M_j|\Re z)$。对所有排序相加即给 $F_{Z,L}$ 的全纯延拓，且对任意 $a>0$，
$$
            |F_{Z,L}(z)|\le C_a L^n\qquad(\Re z\ge a/2).            \tag{5}
$$
只在实际乘法有界时使用此式，未对未截断面磁场主张乘法算子有界。

## 去掉截断

取 $J_L=F_{Z,2L}-F_{Z,L}$。在上、下两个以 $a/2$ 为顶点的右象限，对 $\log(z-a/2)$ 用三线定理。实边界用 (4)，另一边界用 (5)，得到
$$
            |J_L(z)|\le C_a L^n
                  \exp\!\left[-cL^2
                          \left(1-\frac{2}{\pi}|\arg(z-a/2)|\right)
                       \right].
$$
在 $\Re z\ge a$ 上括号至少为 $c_a/(1+|z|)$。沿 $L=2^k$ 对上式求和，在每个右半平面内紧集一致收敛，且和至多 $C_a(1+|z|)^{n/2}$，以 $L\asymp(1+|z|)^{1/2}$ 分段即可。结合 (4) 与 $F_{Z,1}$ 得 (1)。

若 (2) 左边成立，取 $0<a<h$，在 $\Re z>a$ 上 $J(z)=(1+z)^{-n}(F_X(z)-F_Y(z))$ 有界全纯。如其不恒为零，取一枚 $x>a$ 使 $J(x)\ne0$。用
$$
            w=\frac{z-x}{z+x-2a}
$$
送到单位圆盘。给出的无穷多个零点 $z_j=(2j+1)h$ 的像 $w_j$ 满足 $1-|w_j|\asymp 1/j$ 于大 $j$。将盘内有界函数除以前 $k$ 个零点对应的有限 Blaschke 乘积，所得函数依然有同一上盖。为证可在半径趋于一的同心圆上用最大模原理，此有限乘积的模在圆上趋于一且一致。故 $|J(x)|\le\|J\|_\infty\prod_{j<k}|w_j|\to0$，矛盾。由全纯唯一性得 (2)。同一论证允许任意趋于正无穷、互异且倒数和发散的取样点列。
