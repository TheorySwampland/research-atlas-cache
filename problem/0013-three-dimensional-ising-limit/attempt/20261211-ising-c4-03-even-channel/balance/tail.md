# 正弦列的平坦损失

本端 ising-03，Lacia。采用[速度稿](speed.md)的版本、约定与全部条件，另用 02 [单纤维接触稿](../../20261211-ising-c4-02-entropy/balance/zero.md)的正弦支撑比较、[端点平衡 (6)–(7)](../../20261211-ising-c4-02-entropy/balance/return.md#正性和较弱的端点条件)。这一页在 06 [单边上盖 (5)](../../20261211-c4-06-exterior-response/scalar/residue.md)的同一思路上处理无限测度，文中的证明不以该上盖为前提。仍为候选输入下的推导。

## 结论

令 $p,r>0$，$G_{p}(\lambda)=\sqrt{\pi/2}\,p e^{-p\lambda}$，$\mathcal S$ 为酉正弦变换。在每条切线上置
$$
  W_{p,X}(R)=\mathbf 1_{\Lambda\le R}J_{w,X}
                            \mathcal S(\mathbf 1_{\lambda>R}G_{p}).
$$
以 $d\Pi=2R\,dR\,dm(X)$。则 $W_{p}\in L^{2}(d\Pi)$，且有
$$
 \boxed{\qquad
   P_{-}\big(\log(p/r)\big)-P_{+}\big(\log(p/r)\big)
          =2\sqrt{pr}\int\langle W_{p,X}(R),W_{r,X}(R)\rangle\,d\Pi .
       \qquad}                                                      \tag{1}
$$
特别地，$P_{-}-P_{+}$ 为实轴上连续正半定函数。证明中一枚固定切线上的剪切谱只要求质量增长 $D_{X}([0,L])\le CL$。

## 异号的对角正规值

沿用[速度稿 (4)](speed.md)，$K_{X}(p,r)=D_{X}[b_{pr}]+k_{X}(p,r)$。当 $pr<0$ 时固定 $r$，把
$$
    u(p)=4pr\,a_{pr},\qquad
    v_{X}(p)=\frac{2(p-r)^{2}}{r^{2}}L_{X}(p,r)
$$
分别改成减去在 $p=-r$ 的一次 Taylor 多项式后的余项，再除以 $(p+r)^{2}$。记结果为 $\widetilde b_{pr}$ 和 $\widetilde k_{X}(p,r)$，包括在 $p=-r$ 的连续值。因 $D_{X}[u(p)]+v_{X}(p)=(p+r)^{2}K_{X}(p,r)$，两份减项精确消去，故所有 $pr<0$ 都有
$$
 \begin{gathered}
       K_{X}(p,r)=D_{X}[\widetilde b_{pr}]+\widetilde k_{X}(p,r),\\
       \int_{0}^{\infty}\widetilde b_{pr}(M)dM=0,\qquad
       \int_{S}\widetilde k_{X}(p,r)\,dm(X)=k(p,r).                  \tag{2}
 \end{gathered}
$$
第一项积分由 $\int a_{pr}dM=0$ 在整个异号区成立及质量变量的可积支配给出。第二项用速度稿中 $v_{X}$ 的局部全纯可积上盖和其积分在 $p=-r$ 至少二阶消失。对固定 $p,r$，$\widetilde b_{pr}$ 为有界有理函数，在无穷处 $O(M^{-2})$。因此下文直接作包含对角的有限 Gram 核比较，不需将奇点附近的非绝对可积密度分开取极限。

## 逐切线的投影差

显式地，
$$
 H_{p,R}(M)=\mathcal S(\mathbf 1_{\lambda>R}G_{p})(M)
         =\frac{p e^{-pR}\big(M\cos(MR)+p\sin(MR)\big)}{p^{2}+M^{2}} .
$$
$R=0$ 时记 $w_{p}=J_{w}H_{p,0}$，即 $Z_{p}$ 的横反射奇部。正弦支撑给 $\mathbf1_{\Lambda>R}J_{w}H_{p,R}=\mathbf1_{\Lambda>R}w_{p}$。截在 $[0,R]$ 的光滑近似按接触稿的做法取统一变差上盖，正弦变换在大质量为 $O_{p,R}(1/M)$，足以在真实 $L^{2}(dD_{X})$ 中传递。令
$$
       d_{pr}(M)=\int_{0}^{\infty}2R H_{p,R}(M)H_{r,R}(M)\,dR .
$$
这份 $d_{pr}$ 为本页记号。由 $|H_{p,R}(M)|\le C_{p}e^{-pR}/(1+M)$，$d_{pr}$ 连续且相应积分可在任一纤维绝对换序。用投影的正交分解及长度谱层积分，
$$
 \begin{aligned}
  2\int_{0}^{\infty}2R\langle W_{p,X}(R),W_{r,X}(R)\rangle\,dR
    &=2D_{X}[d_{pr}]-2\langle\Lambda w_{p},\Lambda w_{r}\rangle_{X}\\
    &=D_{X}[2d_{pr}-b_{pr}+\widetilde b_{p,-r}]
                       +\widetilde k_{X}(p,-r)-k_{X}(p,r).
 \end{aligned}                                                      \tag{3}
$$
第二行用了 $2\langle\Lambda w_{p},\Lambda w_{r}\rangle_{X}=K_{X}(p,r)-K_{X}(p,-r)$ 及 (2)。在普通 Lebesgue 质量下由 Plancherel，
$$
      \int_{0}^{\infty}d_{pr}(M)\,dM
         =\int_{0}^{\infty}\lambda^{2}G_{p}G_{r}\,d\lambda
         =\frac{\pi pr}{(p+r)^{3}}
         =\tfrac12\int_{0}^{\infty}b_{pr}(M)\,dM.
$$
因此 $2d_{pr}-b_{pr}+\widetilde b_{p,-r}$ 的质量积分为零，且其两端足以使用[速度稿中 (6) 后的原函数](speed.md#整项积分与全实轴)。故 (3) 中的整份 $D_{X}$ 项为连续有界中心函数的有界轨道导数。

先取 $p=r$，(3) 左边非负，最右边两项均在 $L^{1}(m)$，所以中心导数的负部可积。由 02 端点平衡的单侧版本，导数本身可积且积分为零。因此 $W_{p}$ 具有所称二次可积性。任意 $p,r>0$ 再用 Cauchy 得左侧绝对可积，同样去掉中心导数，随后对 $k$ 用负一次齐次性，即为 (1)。

本页的结论不要求平坦余弦列和正弦列分别有有限总质量。尚未由正半定性证明 $P_{-}=P_{+}$ 或 $B=0$。
