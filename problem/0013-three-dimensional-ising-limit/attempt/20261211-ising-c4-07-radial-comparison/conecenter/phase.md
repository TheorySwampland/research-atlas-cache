# 有限损失的实频平移与首阶相位

Lacia，ising-c4-07。沿用[高频半环稿 (1)–(9)](annulus.md)的记号及候选前提，特别是零长度排除。以下假设 $K_*<\infty$，设 $c_*=64K_*$。直接在实轴取 $m$ 的范数一边界值。取任意 $h_N>0$，满足
$$
       \liminf_{N\to\infty}h_N>0,\qquad h_N/N\longrightarrow0 .
$$
不要求 $h_N$ 发散，可固定等于一。则对任意 $\chi\in C_c^\infty(0,\infty)$ 和 $\operatorname{Im}s\ge0$，
$$
   \boxed{\displaystyle
   \lim_{N\to\infty}\frac1{h_N}
     \int_{\mathbb R}\chi(x/N)
          \big(\langle m(x),m(x+s h_N)\rangle-1\big)\,dx
       =i s\, c_*\int_0^\infty\chi(r)\frac{dr}{r}.}                 \tag{1}
$$
这里是迹列的 Mellin 乘子。实 $s$ 时的相位并非[双迹真实跳跃](../orbit/cut.md)本身，频率变量也不同。尤其任取 $a>1$，
$$
   \boxed{\displaystyle
       \int_N^{aN}\|m(x+s h_N)-m(x)\|^2\,dx=o(h_N).
       }                                                            \tag{2}
$$
这比除以区间长 $N$ 后趋零更强。固定 $s$ 可任取，包括复平移和实轴上的双边界值。

## 移动高度与正定核

写 $D_y(x)=1-\|m(x+iy)\|^2$。对 $\liminf y_N>0$ 且 $y_N=o(N)$，
$$
      \int\chi(x/N)D_{y_N}(x)\frac{dx}{y_N}
           \longrightarrow 2c_*\int\chi(r)\frac{dr}{r}.            \tag{3}
$$
事实上将[半环稿 (6)](annulus.md#距实轴不同高度的损失)上界改用任意固定的严格正下盖，仍可使用 (5) 的单调性。下盖的测试高度为 $x\tan\delta$，对固定小 $\delta$ 最终大于 $y_N$。因而 (3) 也允许高度随 $x$ 变化，只要在固定比例紧片满足同样的统一条件。取 $\chi$ 为固定比例区间指示函数时同样成立。

记 $k(z)$ 为[半环稿 (7)](annulus.md#距实轴不同高度的损失)的全纯核向量。固定 $0<p<q<\infty$，对 $\operatorname{Im}z>0$ 考虑 $x\mapsto k(x+h_Nz)-k(x+i h_N)$ 在 $[pN,qN]$ 上的二次范数。由 (3) 及正定核的对角公式，其在 $z$ 紧集上一致有界，因为实部平移为 $o(N)$。由该稿 (8) 及 (3) 知其在 $z=i t,\ t>0$ 的范数趋零。用同一标量化全纯紧性，知范数在整个开上半平面的紧片一致趋零。于是对任意两个内点 $z,w$，
$$
 \begin{split}
  &\int\chi(x/N)\langle k(x+h_N z),k(x+h_N w)\rangle dx
                  \longrightarrow c_*\int\chi(r)\frac{dr}{r},\\
  &\frac1{h_N}\int\chi(x/N)
    \big(\langle m(x+h_N z),m(x+h_N w)\rangle-1\big)\,dx
                  \longrightarrow i(w-\bar z)c_*\int\chi(r)\frac{dr}{r}.
 \end{split}                                                        \tag{4}
$$
第一式用 Cauchy 不等式把两核向量同时换为 $k(x+i h_N)$。第二式直接还原正定核。

## 把两端共同推向实轴

固定 $\epsilon\in(0,1)$，令 $y=\epsilon h_N$。写 $u(x)=m(x)$，$v(x)=m(x+s h_N)$，后者允许在上半平面内。以 $P_y$ 为水平 Poisson 卷积，则
$$
          P_yu(x)=m(x+iy),\qquad P_yv(x)=m(x+s h_N+iy).
$$
同一概率核下作协方差估计有
$$
 \begin{split}
 &|P_y\langle u,v\rangle(x)-\langle P_yu(x),P_yv(x)\rangle|\\
 &\qquad\le
      D_y(x)^{1/2}
       D_{y+h_N\operatorname{Im}s}(x+h_N\operatorname{Re}s)^{1/2}.
 \end{split}
$$
第一槽用 $P_y\|u\|^2=1$，第二槽用 $P_y\|v\|^2\le1$。乘 $|\chi(x/N)|$ 积分再除以 $h_N$，由 (3) 和 Cauchy 得到上极限至多
$C_{\chi,c_*}\sqrt{\epsilon(\epsilon+\operatorname{Im}s)}$。可用覆盖支撑的稍大比例区间，因为 $s$ 固定且 $h_N=o(N)$。

还有一次 Poisson 平均可移到测试上，
$$
       \|P_y[\chi(\cdot/N)]-\chi(\cdot/N)\|_1\le C_\chi y .
$$
确实换元到 $N=1$，以核的偶性使用对称二阶差，在位移 $r$ 时一次范数至多 $C_\chi\min(1,r^2)$，与宽 $y/N$ 的 Poisson 核相积后积分为 $O_\chi(y/N)$。由于 $|\langle u,v\rangle|\le1$，这一步在除以 $h_N$ 后只付 $O_\chi(\epsilon)$。

因此 (1) 左侧与 (4) 的 $z=i\epsilon,w=s+i\epsilon$ 版本的差有随 $\epsilon\downarrow0$ 而趋零的上极限，证明 (1)。此处没有为单个边界值假定逐频率导数。对于非负 $\chi$，把被积内积取实部乘负二，补上第二槽的范数平方减一。若 $\operatorname{Im}s>0$，由 (3) 补项恰好消去 $2c_*\operatorname{Im}s$ 的积分，若 $s$ 为实，两项极限皆为零。用一枚在 $[1,a]$ 上不小于一的非负窗上盖，即得 (2)。
