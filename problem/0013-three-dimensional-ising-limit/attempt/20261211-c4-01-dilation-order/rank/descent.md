# 正窗首根的近取等必须传回单胞

ising-01 · Lacia。候选。采用[磁荷阵列 (1)–(6)](array.md)、[截顶严格性 (1)](../covariance/cap.md)、[全排名严格性 (10)](transfer.md)和[总质量版 (2)](mass.md)。这里不要求同窗三次严格差。考察按大侧实际磁荷重铺后有一个光滑极限的情形，不对所有临界浓集团作此假设。

## 首根余量

取[总质量稿](mass.md)的宏观场对及共同短距族，固定 $1<c\le\infty$，不取 $c=1$；固定正宽截顶已给任一极限对在光滑非零正窗上的首根严格序。在此族中取 $(Z_n,W_n)\to (Z,W)$，$g_{Z_n}(1)=1$。设 $v_i$ 为两侧共同使用的第 $n$ 行，记
$$
     f_n=\sum_i v_i,\qquad F_{W_n}(f_n)=1,\qquad
           F_{Z_n}(f_n)=1-\delta_n,\qquad \delta_n\downarrow0 .
$$
为免涉及个别非光滑窗的严格性，先取非负非零光滑紧支体窗。假设 $F_{W_n}(v_i)<1$，且[阵列条件 (1)](array.md)对 $W_n$、$q_i=J_{W_n}(v_i)$ 成立，极限 $h$ 光滑。这里的 $\delta_n$ 只须趋零。定义
$$
      d_{i,n}=1-F_{Z_n}(v_i),\qquad d_n=\min_i d_{i,n} .
$$
则
$$
 \boxed{\qquad
       F_W(h)=1,\qquad 0<\sigma=F_Z(h)<1,\qquad
        1\le\liminf_n\frac{d_n}{\delta_n}
        \le\limsup_n\frac{d_n}{\delta_n}\le\frac1{1-\sigma}.
 \qquad}                                                           \tag{1}
$$
所以即使合窗包含任意多枚胞，只要外层表满足上述紧性，合窗的临界接触必须在某一枚胞中以同阶余量重现。该胞不必贡献固定比例的原质量或固定比例的有效荷。

第一式由[阵列 (6)](array.md#越根与方向)得出，$h=0$ 同样不可能。第二式用严格性。左下盖是正窗单调。反设有固定 $L>1/(1-\sigma)$ 使某子列 $d_n\ge L\delta_n$。令 $a_n=(1-\delta_n)^{-1}$。正分式中每一份正倒根 $\lambda$ 满足 $\tau=1-\lambda\ge L\delta_n$，且
$$
       \frac{a_n(1-\lambda^2)}{1-a_n^2\lambda^2}
        =\frac{\tau}{\tau-\delta_n}
              \frac{(1-\delta_n)(1+\lambda)}{1-\delta_n+\lambda}
                      \le\frac{L}{L-1}.
                                                                    \tag{2}
$$
所以 $q_i^+=J_{Z_n}(a_n v_i)\le L q_i/(L-1)$，这里用过首根前的 $J_{Z_n}(v_i)\le q_i$。由共同尺度可比性，$a_n v_i$ 满足 $Z_n$ 的阵列上盖。取有效荷极限 $h^+\,dx$，则 $0\le h^+\le Lh/(L-1)$，特别 $F_Z(h^+)<1$。但 $F_{Z_n}(a_n f_n)=1$，与[阵列 (6)](array.md)的首个方向矛盾。得 (1)。

## 没有单胞单独决定首根时

若在某子列有 $d_n\ge(1+\epsilon)\delta_n$，$\epsilon>0$ 固定，则还有如下结论。对任意
$$
                    L> \max\{1+\epsilon,\ 1/(1-\sigma)\},
$$
令 $\eta_i$ 为 $J_{Z_n}(t v_i)$ 的单腿正谱。沿此子列有
$$
  \boxed{\qquad
      \liminf_n\sum_i
        \int_{\{1-\lambda\le L\delta_n\}}
                 \frac{d\eta_i(\lambda)}{1-\lambda^2}>0 .
      \qquad}                                                     \tag{3}
$$
尤其对 $d_{i,n}\le L\delta_n$ 的各胞求和，大侧磁荷总和有正下盖，同一批胞的原质量总和除以 $\delta_n$ 趋向无穷。

确实若 (3) 左边为零，取达到零的子列。按 (2)，$q_i^+\le (1+\epsilon)q_i/\epsilon$，故有相同的阵列上盖。谱积分中 $1-\lambda>L\delta_n$ 部分可用更好的 $L/(L-1)$，其余部分按刚才的共同上盖及 (3) 的反设，求和后趋零。故每个极限仍有 $h^+\le Lh/(L-1)$，同样矛盾。积分被 $q_i$ 所盖且只在所列的胞上有贡献。又 $1-\lambda^2\ge\delta_n$，每份分子按[总质量 (2)](mass.md)至多为 $o(1)|v_i|$，误差对各胞一致。这给原质量结论。

若一列窗口有相同的阵列控制且所有胞的小侧首根倒数一致远离一，(1) 即排除合窗近取等。若 $d_n/\delta_n\to1$，(3) 可以失去对单胞放大因子的控制。此时 (1) 本身仍有效。上面的常数依赖外层形状通过 $\sigma$，没有把固定阵列极限上的严格性用于形状同时逃逸的情形。
