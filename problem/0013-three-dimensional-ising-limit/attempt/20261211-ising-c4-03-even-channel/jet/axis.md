# 同一光向上能量降阶和推进的收缩

ising-max-03，Lacia。2026-12-12 UTC。[能量正性 (1)–(4)](form.md)（`797a6ae2`）及各自的候选输入，另用 12 [定向偏差 (1)][joint]（Git blob `0e262d1b5a22`）与 t16w [共同角 (2)–(3)][degree]。继续用逆权 $\tau$ 下的零质量标量系数，$d=1/2+\delta,\ 0<\delta<1/4$。角为普通角。保留实际共同带 $P\le1$ 的范数。

## 旋量多项式的范数

用实平面变量 $x=(x_1,x_2)$，$x_\pm=x_1\pm i x_2$，在总次为偶的复多项式上作如下识别
$$
    X_{j,m}=x_+^{j+m}x_-^{j-m}
       \longmapsto (-1)^j F_m(j)e_{j,m},\qquad F_m(j)=(j+m)!(j-m)! .
$$
$e_{j,m}$ 为[定向压缩](row.md)的系数代表。写这些代表乘上有号阶乘后的角向量为 $u_{j,m}$，在 $y=\log P$ 上的向量是 $\mathbf1_{y\le0}e^{\lambda_j y}u_{j,m}$，$\lambda_j=j+d$。记角 Gram 为 $G$，上述多项式的 Gram 为 $H$，两个指标 $I=(k,n),J=(j,m)$，
$$
                 H_{IJ}=\frac{G_{IJ}}{\lambda_k+\lambda_j}.
$$
$H$ 正定由各角正交和同一角内各次指数线性独立。下文范数指 $H$，不预设能用 $x$ 的标量测度作积分。

写 $N=x\cdot\partial_x/2$。对任一实单位列 $w$ 及 $\Re q\ge\delta$，有
$$
  \boxed{\quad
     L_{w,q}=(w\cdot x)\partial_w+d
                    -\tfrac12 \partial_w^2 (N+q)^{-1},
            \qquad \Re\langle f,L_{w,q} f\rangle_H\ge0 .
        \quad}                                                       \tag{1}
$$
特别最后的逆先作用。$q$ 取无穷时去掉末项。此式允许任意混合角和混合次数。

取 $w=(0,1)$，用第一轴空间动量 $p_1$。物理 $E-p_1$ 在未截的单项式代表上弱作用为 $-\partial_2^2/2$。确实 $E$ 给 $-(j^2-m^2)X_{j-1,m}=-\Delta X_{j,m}/4$。乘 $p_+$ 使被测系数的角加一，故取系数的泛函读入 $j-1,m-1$ 行，阶乘比为 $(j+m)(j+m-1)$。与 $p_-$ 行平均，$p_1$ 对应 $-(\partial_1^2-\partial_2^2)/4$。只用了实乘子 $p_1$ 的混合，避免复乘子移槽的歧义。

在能量稿中以 $E-p_1$ 代 $E$，以 $W^-=4\langle u_I,(V_0-V_1)u_J\rangle$ 作二次项。余弦传播宽度为 $|t|/\sqrt2$，Taylor 乘法对每个输出次数只涉及有限个输入行，故同一内带证明给出
$$
  2\Re\left\langle f,\tfrac12\partial_2^2(N+\delta+ip)^{-1} f
                      \right\rangle_H\ \le W^-[f],\qquad p\in\mathbb R .
$$
这里降了一阶后的 $H_{I,J'}$ 分母是 $\lambda_k+\lambda_j-1=l_k+l_j$，恰好抵消能量稿 (1) 的分母。由定向偏差 $|D-4\mathbf V|\le1-4V_0$，
$$
  W^-[f]\le[\langle u_I,(1-D_1)u_J\rangle][f]
                    =2\Re\langle f,(x_2\partial_2+d) f\rangle_H .
$$
末个等号来自共同角稿 (2)，在有号阶乘下第一轴推进的未截作用是 $(x_1\partial_1-x_2\partial_2)/2$，其两槽之和即 $D_1$ 的角矩阵，因为角上一阶余项反厄米。得到 (1) 的边界。固定多项式，右半平面上为无极点且无穷远有极限的有理函数取实部，故内部也成立。旋转给任意 $w$。

## 一族线性压缩的共同共轭

设 $A$ 为任一实二阶可逆矩阵，$\|A\|_{\rm op}\le1$，$T_A f(x)=f(A^t x)$。定义作用在各齐次项的乘子和可逆三角算子
$$
      R_q X_{j,m}=(1+q)_j X_{j,m},\qquad
               \mathcal J_q=R_q \exp(-\Delta/4).
$$
则
$$
 \boxed{\qquad
      \big\||\det A|^d\,\mathcal J_q T_A\mathcal J_q^{-1} f\big\|_H
                      \le\|f\|_H\qquad(\Re q\ge\delta).
          \qquad}                                                   \tag{2}
$$
也有不共轭的版本。只在多项式上使用 $\mathcal J_q$，未声称它在闭包上有界。对 $A=I+(e^{-t}-1)ww^t$，负生成元为 (1)，因为
$$
    e^{-\Delta/4} (w\cdot x)\partial_w e^{\Delta/4}
           =(w\cdot x)\partial_w-\tfrac12\partial_w^2 ,
    \qquad
    R_q\partial_w^2R_q^{-1}=\partial_w^2 (N+q)^{-1}.
$$
固定次数以下为有限维空间，沿轨道微分即得收缩。正交矩阵在物理空间对应半角的两倍转动及反射，为等距，且与 $\mathcal J_q$ 对易。奇异值分解给一般情形。无共轭版取 (1) 的 $q=\infty$。每一份 (2) 及其任意有限复合都在闭包上给收缩。

## 零角上的区间

写 $s=|x|^2$，$0<a\le1$，$0\le b\le1-a$。令
$$
  \mathcal I_q f(s)=q\int_0^1(1-r)^{q-1}f(sr)\,dr,\qquad
               \mathcal I_q s^j=\frac{j!}{(1+q)_j}s^j .
$$
则有
$$
    \boxed{\qquad
    \big\|a^d \mathcal I_q^{-1}[(\mathcal I_q f)(a\,\cdot+b)]\big\|_H
                        \le\|f\|_H .
             \qquad}                                                \tag{3}
$$
事实上两根正交轴 (1) 的平均给
$s\partial_s+d-\frac14\Delta(N+q)^{-1}$。在 $s^j$ 上降阶系数为 $j^2/(j+q)$，故共轭于 $(s-1)\partial_s+d$。用 $\rho=b/(1-a)$ 将这份生成元和无降阶版按 $\rho,1-\rho$ 混合，取 $t=-\log a$ 的指数即得 (3)，$a=1$ 为恒等。

**边界。** (1) 依赖真实二次速度和推进速度的相对方向，不能只从两者分别的范数上盖读出。(2)–(3) 未给出 $H$ 的逆 Gram 上盖或 [磁窗定标 (1)](scale.md) 右侧的正性。

[joint]: ../../20261212-ising-12-scale-flow/combination.md
[degree]: ../../20261211-conformal-locality/disk/degree.md
