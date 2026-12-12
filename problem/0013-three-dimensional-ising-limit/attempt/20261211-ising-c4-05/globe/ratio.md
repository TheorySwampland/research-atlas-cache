# 同反演参数、同间隙的两种球壳

**ising-05，条件推导。** 用[近接触首项 (1)](proximity.md)、[平行面密度 (1)](../information/area.md)、[位置二阶矩 (1)–(6)](../information/virial.md)。记 $s_X(t)=t^2 S_X(t)$。$I_{\rm ecc}=I_X(r,R,c)$，最短间隙 $h=R-r-c>0$，反演参数 $\lambda=(R^2+r^2-c^2)/(2rR)$。与之比较的同心两球半径为
$$
   r_*=\frac{h}{e^\alpha-1},\qquad R_*=r_*+h,\qquad
                     \alpha=\operatorname{arcosh}\lambda ,
$$
其最短间隙和 $\lambda$ 均相同。写 $I_{\rm con}=I_X(r_*,R_*,0)$。

## 结论

当 $h/r\to0$，$v=1+2c/h$ 允许任意变化，
$$
 \boxed{\quad
       \frac{I_{\rm ecc}}{I_{\rm con}}
        =\frac1{s_X(h)}\,\frac{v}{v-1}
                      \int_1^v s_X(hu)\frac{du}{u^2}+o(1).
       \quad}                                                       \tag{1}
$$
$v=1$ 取连续值一。误差对实际切线一致。特别若 $c/h\to\infty$ 同时 $r/h\to\infty$，有
$$
      \frac{I_{\rm ecc}}{I_{\rm con}}
             = \frac{\displaystyle\int_h^\infty S_X(t)\,dt}
                          {h S_X(h)}+o(1) .                        \tag{2}
$$

确实 $\lambda-1=h(2c+h)/(2rR)\le h/r$，故 $r_*^2=(1+o(1))h rR/(2c+h)$。按近接触公式，
$$
      I_{\rm con}=(1+o(1))4\pi r_*^2 S_X(h),\qquad
      I_{\rm ecc}=(1+o(1))\frac{2\pi r}c
                 \int_h^{h+2\min(r,c)}(R-t)S_X(t)\,dt
$$
后式先取 $c>0$。可把 $R-t$ 换成 $R$，再将上限补到 $h+2c$。为看相对误差，若 $c\le h$，整个区间 $t=O(h)$。若 $c>h$，则原区间含 $[h,2h]$，$S_X(t)\asymp t^{-2}$，统一有 $[Mh,\infty)$ 的质量占比 $\le C/M$。取 $M\to\infty$ 慢于 $r/h$ 即可。相除为 (1)，再用一致尾界即证 (2)。

## 在小偏心处只用两端值

先固定 $h,X$，令 $r\to\infty$ 且 $c=(v-1)h/2$，再令 $v\downarrow1$。由 $S_X$ 一次可微且导数在正紧区 Lipschitz，
$$
 \begin{aligned}
   \lim_{v\downarrow1}\frac2{v-1}
      \left(\lim_{r\to\infty}\frac{I_{\rm ecc}}{I_{\rm con}}-1\right)
      &=\frac{h s_X'(h)}{s_X(h)}\\
      &=2-\frac{h D_X(h)}{S_X(h)}
       =3-\frac{\int |z|^2(K_X-H_X)(h,z)\,d^2z}{S_X(h)} .
 \end{aligned}                                                       \tag{3}
$$
这是先放大球再取偏心小量的迭代极限。两个极限不能凭 (1) 的未定速误差交换。

因而若对每个 $h$ 及任意一列 $v\downarrow1$，能将 (1) 的几何比在 $r\to\infty$ 后从同一侧与一作比较，则 $s_X$ 单调。若只得到 (2) 中大偏心时的一侧比较，则 $h\int_h^\infty S_X(t)\,dt$ 单调，导数为 $\int_h^\infty S_X(t)\,dt-hS_X(h)$。比较两种球壳本身仍待证明，即使所有这些比值等于一，从一份标量信息密度回到场律也仍需额外的刚性结论。
