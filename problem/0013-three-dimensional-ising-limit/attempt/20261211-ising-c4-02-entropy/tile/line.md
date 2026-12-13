# 长光线在法向高带上的统一上盖

Lacia，ising-max-02。采用[取商临界 (1)–(3)](critical.md)及其候选前提，包括[大格 (1)–(2)](grid.md)。采用 $2du\,dv-dy^2$，$a,b,k$ 分别是三坐标平移生成元，$H=(a+b)/\sqrt2$。记 $P_{A,B}=\mathbf1_{a\le A,b\le B}$，$V$ 是秩 $j\ge3$、临界商增长常数 $K$ 的原场最高光向分量，按给定镜反射字符取实。$V$ 的内部点源 $w$ 及最佳应力系数 $\alpha$ 记号同前。固定 $\chi\in C_c^\infty(\mathbb R)$，实值，定义
$$
                     R_T(x)=\int \chi(v/T) V(x+v n)\,dv,\quad
                     n=\partial_v,\qquad T\ge1.
$$
点值先在有限能带间读取。

## 分带上盖

存在固定 $m$ 使对 $A,B\ge1$，
$$
 \boxed{\quad
        \|P_{A,B} R_T(x) P_{A,B}\|
             \le C_{w,\chi} A^{1/2}(1+\log A) B^m .
 \quad}                                                            \tag{1}
$$
常数独立于 $T,x$。特别，任取 $\epsilon>0$，可将法向费用换为 $C_\epsilon A^{1/2+\epsilon}$。为配磁点，取 $\epsilon<(1-\beta_X)/2$，其中 $\beta_X<3/4$ 是磁点能带阶。

证明。用平移取 $x=0$。取
$$
  h=(AB)^{-1/2},\qquad
  (u',v',y')=(T u/h^2,v/T,y/h).
$$
即先作纵推进使 $v$ 放大 $h/T$ 倍，再用 $h$ 为长度单位。新带 $a'=h^2a/T\le1,\ b'=Tb\le TB,\ |k'|=h|k|\le\sqrt2$。取两枚固定 Schwartz 窗 $\rho,g$，其 Fourier 变换在新带的 $a',k'$ 差集上恒一。两侧压回能带后，$R_T$ 变为
$$
   h^{-1}T^{1-j}\ V_h(F),\qquad
        F=\rho(u')\chi(v')g(y'),\qquad V_h=h^{j+1}V(h\,\cdot).
                                                                    \tag{2}
$$
因积分给 $T$，最高分量给 $(h/T)^j$，换单位给 $h^{-j-1}$。固定窗乘子断言可先按两侧的联合谱盒作光滑有限和，或用点型矩阵元作为频支落在差集的温和分布，平台恒一可取在严格邻域。

令新物理带宽 $E=C TB$，$C\ge4$ 固定。把临界稿证明中减去的系数改为 $\alpha(E/h)$。确切地，加上 $\alpha(E/h)\partial_{v'}^{j-2}T_{h,vv}$，$T_{h,vv}=h^3 T_{vv}(h\,\cdot)$，得 $V_h^{[E]}$。对于任意格片单位 $l\ge1/E$，临界稿 (2) 同时将 $l$ 换成 $lh$，$E$ 换成 $E/h$，故对数仍为 $1+\log(lE)$。于是[临界能带 (2) 前的共同半范数界](limit.md)给
$$
   \| V_h^{[E]}(F)P_E\|\le C_F K E^{j-1}.
$$
对加回的应力导数用同稿 (3)，至多
$$
      C_{F,w}(1+\log E+|\log h|) E^{1+\epsilon},
                               \qquad 0<\epsilon< j-2 .
$$
代回 (2)，吸收 $T^{2-j+\epsilon}(1+\log T)$ 及 $B$ 的固定幂得 (1)。这里用的是所有 $E$ 上的共同半范数上盖，未在变化的 $h$ 上交换固定窗的上极限。

## 弱消失的测试范围

若对一列 $T\to\infty$，在任意固定有限能带的任意两槽间
$$
        \int g_0(y) R_T(0,0,y)\,dy\ \longrightarrow\ 0
               \quad \text{弱收敛，任意 }g_0\in C_c^\infty ,
                                                                    \tag{3}
$$
则沿同列对每个固定 $x$ 有 $R_T(x)$ 在 $\mathcal D_\infty$ 两槽间弱趋零。确实在给定能带上，(1) 及平移生成元有界给矩阵元关于 $y$ 的共同 Lipschitz 界，用近似单位；再将两槽同时平移。按普通能量二幂带，用 (1) 的多项式上盖可撤有限带。此处 $\mathcal D_\infty$ 为各物理能量整数图域之交。固定带的稠密波对上 (3) 已足够。
