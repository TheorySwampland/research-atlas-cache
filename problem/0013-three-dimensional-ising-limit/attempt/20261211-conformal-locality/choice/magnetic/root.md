# 首根和所有高阶幂和的一致平面斜率

用[平面展开](planar.md)及所列输入。对任一实际磁切线 $X$，记同一平面上的协方差为 $K(f,g)$，方差 $V(f)=K(f,f)$。取固定**处处正**的平面 Schwartz 窗 $f$，记 $f_a(z)=a^{-2}f(z/a)$。令 $\lambda_j(f)$ 为 $E\exp(i tX(f))$ 沿正实轴的零点的逆平方，按重数递减排列，缺项填零。记

$$
  D_1(f)=\tfrac12 V(f),\qquad
  D_m(f)=\left(\frac{m\,(-1)^{m-1}\kappa_{2m}(X(f))}{(2m)!}\right)^{1/m}
        =\|\lambda(f)\|_{\ell^m}\quad (m\ge2),\qquad
  D_\infty(f)=\lambda_1(f).
$$

**结论。** 存在 $0<c_f<C_f<\infty$，使对任意一枚实际磁切线、$1\le m\le\infty$ 的所有上述指标、$0<a<b$，

$$
    \boxed{\quad
       c_f\log(b/a)
         \le \log\frac{D_m(f_a)}{D_m(f_b)}
         \le C_f\log(b/a).
    \quad}                                                          \tag{1}
$$

包括最小正零点自身的对数增量，常数相应除以二。无需平面首根单纯性。两侧的磁单位相同。此结论不含 $D_m/V$ 的比较。

## 和阶数无关的测试权估计

对任意非负平面 Schwartz 窗 $0\le h\le k$，

$$
      0\le D_m(k)-D_m(h)\le\tfrac12[V(k)-V(h)].                     \tag{2}
$$

在有限图上每枚正根的逆平方随非负测试权增加而非减，所有逆平方的和为半方差，见[逐根比较](../../../20261211-tangent-uniqueness/field/first-zero.md)及[根组比较 (3)](../../../20261211-tangent-uniqueness/field/simple-zero.md)。故 (2) 是 $\ell^m$ 反三角不等式和 $\ell^1$ 上盖。以平面格窗取极限，用[面迹收敛](../../../20261211-tangent-uniqueness/fk/trace.md)及 Wick 界传递所有矩和整函数的局部一致收敛。每一固定排名的逆平方收敛，且第 $j$ 项至多 $V/(2j)$，从而 $m\ge2$ 时 $\ell^m$ 尾一致可忽略，$m=1$ 时只用半方差。上述估计也适用于可由连续截断得到的非负连续快降窗。取两窗的逐点最大最小值便给

$$
       |D_m(h)-D_m(k)|\le K(|h-k|,(h+k)/2).                         \tag{3}
$$

以下临时以 $V(f)=1$ 为每一切线的磁单位。在此单位下有

$$
      0<d_f\le D_\infty(f)\le D_m(f)\le\tfrac12.                    \tag{4}
$$

事实上 $D_2(f)^2\le D_\infty(f)V(f)/2$，而 $D_2(f)$ 有一致严格下界。可先取非零紧支光滑窗 $h\le f$。由[平面展开 (6)](planar.md)的 $m=2$ 情形，$D_2(h)^2$ 的下降量在 $[1,2]$ 有严格下界，因为 $V(h_a)$ 在此区间的下界随切线一致。也可以直接积分分离四点非高斯下界。前者只需[平面展开](planar.md)所列输入。

## 从远窗搬回少量质量

在上述临时单位下，存在紧支光滑 $0\le p\le f$ 及 $q\ge0$，使 $\int q=\int p$ 且

$$
                  K(f,f-p+q)\le d_f/8
$$

对全部实际切线成立。先截去 $f$ 的尾，再把与 $p$ 等质量的固定小窗平移到充分远处。这里用的是同一单位下统一的面二点局部可积上盖及远处幂衰减。对充分小的 $\varepsilon>0$，$f+\varepsilon(p-q)$ 仍非负，因为 $q$ 紧支而 $f$ 处处正。以 $(1+\varepsilon)f$ 为上窗用 (2) 得

$$
  D_m(f+\varepsilon(p-q))
    \ge (1+\varepsilon)^2D_m(f)
                     -\varepsilon(1+\varepsilon)K(f,f-p+q)
    \ge D_m(f)+d_f\varepsilon .                                     \tag{5}
$$

这也适用于任意重新伸缩后再按 $V(f)=1$ 定标的切线。重回原单位时 (5) 的增益为 $d_f\varepsilon V(f)$。

取紧支光滑向量场 $v$ 使 $-\mathrm{div}(fv)=p-q$。具体地令 $w=q-p$，$\bar w(y)=\int w(x,y)\,dx$，选一维光滑紧支积分一的 $\rho$。可取

$$
       (fv)_1(x,y)=\int_{-\infty}^x[w(a,y)-\rho(a)\bar w(y)]\,da,
       \qquad
       (fv)_2(x,y)=\rho(x)\int_{-\infty}^y\bar w(b)\,db .
$$

两个分量均紧支，故可除以 $f$。选 $\delta>0$ 使 $\delta\|\nabla v\|_\infty<1/4$。运动 $T_t(z)=(1+t)(z+\delta t v(z))$ 在充分短的时间 $0\le t\le t_0$ 内逐对拉开，这是将各对距离的对数导数下界为 $1/(1+t)-\delta\|\nabla v\|_\infty/(1-t\delta\|\nabla v\|_\infty)$。由[逐边公式 (2)](planar.md)，$D_m((T_t)_\# f)\le D_m(f)$。逐阶积分时用非负分离核及 Wick 界，$m=\infty$ 再令有限阶趋于无穷。

另一方面，$\mathrm{id}+\delta t v$ 推前 $f$ 后等于 $f+\delta t(p-q)+O_{C^\infty_c}(t^2)$。误差在一个固定紧集上，故由 (3) 对所有阶的影响均为 $O_f(t^2)$。应用归一伸缩切线上的 (5) 得

$$
       D_m(f)\ge D_m((T_t)_\# f)
              \ge D_m(f_{1+t})+d_f\delta t V(f_{1+t})-C_f t^2 .
$$

在临时单位下 $V(f_{1+t})=1+O_f(t)$，由 (3) 反向的差值上盖也是 $O_f(t)$。由 (4) 可转成对数界。将此短程界用在任意伸缩后重新定标的实际切线上，细分 $[a,b]$ 即得 (1)。
