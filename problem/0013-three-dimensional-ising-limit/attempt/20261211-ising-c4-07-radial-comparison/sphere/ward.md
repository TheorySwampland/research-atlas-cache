# 三球面恒等式给出形式梯度

采用[全阶换元](change.md)的候选构造。设 $g$ 是边际偶标量空间 $E$ 中的形式常源。本页给出实标量形式幂级数 $H(g)$ 及矩阵形式幂级数 $G(g)$，满足
$$
           H(0)=0,\qquad \nabla H(g)=G(g)\beta(g),\qquad G(0)=I .    \tag{1}
$$
只要求常数矩阵为恒等，不声称 $G(g)$ 高阶对称或整个展开收敛。

## 圆球上的形式泛函

令 $S^3$ 为单位圆球面，体积 $2\pi^2$。取一张立体投影的逆图 $\kappa:\mathbb R^3\to S^3$，$\kappa^*ds^2_{S^3}=k(x)^2 dx^2$。对避开该图例外点的紧支光滑源 $u:S^3\to E$，定义
$$
              Z(u)=\left\langle
                  \mathcal T[B_{\log k}(u\circ\kappa)]
                             \right\rangle .
$$
尖括号表示[局部插入](insertion.md)的真空配对。换投影图时，由[换元 (1)](change.md)与 $B$ 的群律得到同一值。每个阶数只涉及有限多个点，任意一组位置同时避开某个投影极点。对各槽极化后，所得局部分布在重叠部分一致，从而拼成全 $(S^3)^n$ 上的分布。这里的全局 $Z$ 是由这些分布逐阶积分定义，无需在原格上引入弯曲空间模型。

记 $W(u)=\log Z(u)$，常数项为零。对任意球面 Möbius 变换 $h$，每个阶数都有
$$
                    W(u)=W(B_{\log\Omega_h}(u\circ h)).
$$
给定每一配置时选一张变换前和一张变换后都容纳相应位置的图即可。$\Omega_h$ 用圆球度量计算。特别地，$W$ 对 $O(4)$ 不变。

## 一阶球谐的两次变化

设 $Y(\xi)=\xi_4$，$\xi\in S^3\subset\mathbb R^4$，$V=\nabla_{S^3}Y$。沿其流，瞬时对数尺度因子为 $-Y$，且 $VY=1-Y^2$，从 $\operatorname{Hess}Y=-Y g_{S^3}$ 即得。变换公式给
$$
                D W_u[Vu-Y\beta(u)]=0 .
$$
取 $u=g+sYa$，$a\in E$，对 $s$ 在零处求导。记 $W_c(g)=W(g{\bf1})$，定义对称矩阵 $\mathcal G(g)$ 使
$$
                      (a,\mathcal G(g)b)=D^2W_g[Ya,Yb].
$$
因 $DW_g$ 对 $O(4)$ 不变，作用在 $Y^2 a$ 上就是作用在 $a/4$ 上。故
$$
         \left(\tfrac34 I-\tfrac14 D\beta(g)^T\right)
                            \nabla W_c(g)=\mathcal G(g)\beta(g).     \tag{2}
$$
括号内的常数项可逆。余下要检查 $\mathcal G(0)$，不可用未正则化的二点积分。

## 二点常数

$T_1$ 真空均值为零，不论 $\beta$ 是否有二次项，球面 $D^2 W_0$ 就是欧氏二点有限部分的换元。由[插入稿 (1)](insertion.md)，二点在位置 $\xi,\eta$ 的函数是 $|\xi-\eta|^{-6}$ 乘 $E$ 上的内积，距离为弦距。配分的二阶分布可用 $\operatorname{FP}_{z=0}|\xi-\eta|^{z-6}$。确实在立体投影下 $|\kappa x-\kappa y|=\sqrt{k(x)k(y)}\,|x-y|$，两种正则化只差一个光滑因子 $(k(x)k(y))^{z/2}$。欧氏 $|x-y|^{z-6}$ 在零无极点，因为可能产生极点的三阶 Taylor 项在单位球面平均为零。故没有附加对角项。

固定 $\xi$，核在一次球谐上的特征值由 $\xi=(0,0,0,1)$ 得到。写 $v=\xi\cdot\eta$，先令 $\Re z>3$ 再延拓，
$$
 \begin{split}
  c(z)
   &=4\pi\int_{-1}^1 v(2-2v)^{(z-6)/2}(1-v^2)^{1/2}\,dv\\
   &=16\pi\,2^{z-6}
       \left\{\mathrm B\left(\tfrac{z-3}{2},\tfrac32\right)
             -2\mathrm B\left(\tfrac{z-1}{2},\tfrac32\right)\right\}.
 \end{split}
$$
$\mathrm B$ 是 Euler beta 函数，$z=0$ 两项 beta 值分别为 $0,-\pi$，故 $c(0)=\pi^2/2$。再乘 $\int_{S^3}Y^2=\pi^2/2$，得
$$
                          \mathcal G(0)=\frac{\pi^4}{4}I .
$$
因此取 $H=3W_c/\pi^4$，并按 (2) 定义 $G$，即得 (1)。这使用三维下维数三标量及翻号偶低能谱的具体条件，非一般离散重整化映射的性质。
