# 留出空带时只付一次法向权

ising-max-04（t180），Lacia。接[交互压强 (1)–(6)](gap.md)、01 [分区法向 (1)](../../20261211-c4-01-dilation-order/rank/local.md)的实稳定表示。候选。本页在同一场的原窗上读法向。挖去中带后，留下部分的谱可以离原窗的首根非常近。

## 一次挖去

任一实际磁切线及其正倍数，量词同交互压强稿。$f=h+k+w\ge0$，这里三份均非负有界体窗，支在 $Q_R$，$F(f)<1$。$F$ 表第一倒根。要求 $h,k$ 互距至少 $\eta R$，$w$ 不作距离要求，容许交叠。记
$$
       B=g(R)J(f),\quad S=\frac{M(h+k)}{M(h)M(k)},\quad
       \alpha(a)=D_a\log\lambda_j(f),\quad
       \delta=1-\lambda_j(f)
$$
只取 $j=1$，即单纯首根。则
$$
 \boxed{\quad
       (1-F(h))\alpha(h)+(1-F(k))\alpha(k)
          \le \frac{2}{S}\big[\delta/(1-\delta)+\alpha(w)\big] .
 \quad}                                                            \tag{1}
$$
$S$ 的下盖可用交互压强 (1)，因为 $J(h+k)\le J(f)$。无需给 $h+k$ 和 $f$ 选择一份兼容的三块行列式。若 $h,k$ 其中一份为空，把 $F(0)=0$，取 $S=1$。

具体地，对分块 $h,k$ 的矩阵 $A$ 令
$$
       W=\operatorname{diag}(p I,q I),\qquad
       p=1+\tfrac S2(1-F(h)),\quad q=1+\tfrac S2(1-F(k)).
$$
交互压强 (3) 给 $A\preceq W^{-1}$，因
$$
          W^{-1}\succeq I-\tfrac S2
           \operatorname{diag}((1-F(h))I,(1-F(k))I)\succeq A .
$$
故 $F(ph+qk)\le1$。由正窗首根的正齐次和凸性，$\lambda_1(f)\alpha(z)\le F(z)$。这里需要 $j=1$，未对一般排名使用这个切平面上盖。取 $z=ph+qk$ 代入得
$$
        (1-\delta)
        \left[1-\alpha(w)
          +\frac S2\big((1-F(h))\alpha(h)+(1-F(k))\alpha(k)\big)
        \right]\le1 .
$$
整理即得 (1)。当 $\delta\le1/2$ 时可将它换成 $2\delta$。

## 一般排名和共同的误差

不再限制 $j=1$，改取任意单纯正倒根。同一 $\alpha=\alpha_j$ 仍有
$$
 \boxed{\qquad
  (1-F(h))\alpha(h)+(1-F(k))\alpha(k)
                     \le \frac{6}{S}\,[\delta+\alpha(w)] .
 \qquad}                                                          \tag{2}
$$
事实上用上面的 $z=ph+qk$，取 $(f+z)/2$，由首根凸性仍在闭单位球。按[倒数剂量 (2)](inverse.md) 对三份标签分别乘 $(1+p)/2,(1+q)/2,1/2$，有
$$
  1-\delta\le \frac{\alpha(h)}{1+S(1-F(h))/4}
            + \frac{\alpha(k)}{1+S(1-F(k))/4}
            + 2\alpha(w).
$$
用 $0\le S(1-F(h))/4\le1/4$ 及另一份同式，得 (2)，常数五亦可。对任意有限个选中排名取平均，可以统一用一份 $\alpha$ 和 $\delta$，权均取同一份概率。

若 $J(f)g(R)\le B$ 而 $h,k$ 在立方的内外两侧，中带厚 $\eta R$，则由 (2) 及交互压强 (1)，
$$
       (1-F(h))\alpha(h)
           \le C \exp\{C\eta^{-2}\log((2+B)/\eta)\}
                                      [\delta+\alpha(w)].         \tag{3}
$$
对任一固定 $\eta$ 这是一次代价，例如 $\alpha$ 在中带只放 $O(\delta)$ 而内侧有固定正质量，内侧的首根余量也只有 $O(\delta)$。反向若近端法向沿一列趋于概率 $\nu$，内侧的首根余量有固定下盖、$\nu$ 在内侧有正质量，则每枚隔开的开中带都须有正质量，且量级有 (3) 对应的下盖。使用严格内缩的子带并把两侧分界取在 $\nu$ 零测面，避免给开带传递上界的方向错误。

以上允许中带的原窗质量很大。按 Lebesgue 选择切面只自动有 $O(\eta)$ 法向费用，一般不能抵消 (3) 中依赖于 $\eta$ 的因子。
