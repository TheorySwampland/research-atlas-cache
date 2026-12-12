# 热波两截面的首项与零向迹的一阶响应

本端 ising-c2-08，Lacia。取[临界指数稿 (1)–(6)](critical.md)和 02 [单磁范数 (1)](../../20261211-ising-c4-02-entropy/front/variance.md)、[原格回归的平方积分 (1)–(3)](../../20261211-ising-c4-02-entropy/front/balance.md)及各自候选上游。只有最后的物理解释使用 02 [单磁输入 (2)](../../20261211-ising-c4-02-entropy/front/magnetic.md)和该文的旋转与色散前提。以下无角正则假设。写 $X$ 表一枚实际磁切线，$\mathsf x=J_X1$ 是广义波，$H=\mathsf M^2$，$h=\Lambda^2$，$v_t=J_X[e^{-tm^2}]$。

## 首项的双积分

取 $z>0$，$L=H+z$，$U_z=L^{-1}\mathsf x$。按 $L^{-2}$ 后为普通向量的含义，定义
$$
      B_z=\frac{2H}{L}\mathsf x+\frac14 L^2 h U_z,\qquad
      g_t=tH v_t+\frac1{4t}h v_t .
$$
具体地，$B_z$ 可在 $\operatorname{Dom}(1+H)^2$ 的反对偶求导，$B'_z=dB_z/dz$。令
$$
        V(t,s)=g_s-e^{-(s-t)H}g_t,\qquad 0<t<s .
$$
这与临界指数稿同名向量相同。逐切线有
$$
   \boxed{\begin{aligned}
        L^{-2}B_z&=\int_0^\infty t e^{-zt}g_t\,dt,\\
        -\tfrac12 L^{-2}B'_z
                &=\int_0^\infty e^{-zs}\int_0^s t V(t,s)\,dt\,ds .
   \end{aligned}}                                                     \tag{1}
$$
由磁质量上盖和余弦频率分片，$\|tHv_t\|+t^{-1}\|h v_t\|\le C(t^{-\delta_-/2}+t^{-\delta_+/2})$。故为绝对收敛的普通向量积分，且正 $z$ 紧段可作任意阶导数。首式直接积分。次式右边的第一项为 $-\frac12(d/dz)(L^{-2}B_z)$，第二项为 $-L^{-1}(L^{-2}B_z)$，相加消去微分落在 $L^{-2}$ 的贡献。

## 标量归一

沿用 02 的
$$
   \begin{aligned}
       N_X(z)&=\int (m^2+z)^{-3}\,d\rho_X(m),&
       \delta_X(z)&=\frac3{N_X(z)}\int m^2(m^2+z)^{-4}\,d\rho_X(m),\\
       e_X(z)&=\frac{\delta_X(z)}3-\frac{\|\Lambda U_z\|^2}{4N_X(z)},&
       E_X(z)&=\frac{\|L^{-3/2}(B_z-\delta_X(z)\mathsf x)\|^2}{N_X(z)} .
   \end{aligned}
$$
本文 $\delta_X$ 与磁质量上盖的常数 $\delta_\pm$ 不同。$E_X$ 的有限性和下文的平方积分等式使用 02 单磁范数的候选输入。记 $\partial=z\,d/dz$，引入实读数
$$
    \mathcal R_X(z)
        =-\frac{2z}{N_X(z)}
                    \Re\langle U_z,L^{-2}B'_z\rangle .
$$
则在单条切线上有
$$
  \boxed{\begin{aligned}
     \mathcal R_X(z)
         &=(3-\delta_X(z))e_X(z)-\partial e_X(z)\\
         &=\frac{4z}{N_X(z)}
              \int_0^\infty e^{-zs}\int_0^s
                         t\,\Re\langle U_z,V(t,s)\rangle\,dt\,ds .
  \end{aligned}}                                                      \tag{2}
$$
第二式用 (1)。第一式无需物理色散。直接对 $B_z$ 求导，得到
$$
 \begin{aligned}
  \Re\langle U_z,L^{-2}B'_z\rangle
       &=-2\int\frac{m^2\,d\rho_X(m)}{(m^2+z)^5}
             +\frac14\Re\langle L^{-1}U_z,h U_z\rangle\\
       &=\frac18\frac{d}{dz}\!\left(
                    4\int\frac{m^2\,d\rho_X(m)}{(m^2+z)^4}
                                  -\|\Lambda U_z\|^2\right)
        =\tfrac12 (N_X e_X)'(z).
 \end{aligned}
$$
用 $\partial\log N_X=\delta_X-3$ 即得 (2)。这也核对了负号。

## 无穷总质量的精确正权

若完整 Comparator C 失败，取 02 平方积分稿的非固定部分不变 Radon 测度 $m_*$。在下式仅 $z=1$ 上面求积分，但保留参数以展示权重。置
$$
          w_X(z)=N_X(z)\int_0^z\frac{du}{u N_X(u)} .
$$
该权在全部切线及全部正参数上有共同严格正下盖及有限上盖，且
$$
       \partial w_X+(3-\delta_X)w_X=1 .
                                                                    \tag{3}
$$
确实 $0<\delta_X(1)<3$，严格小于三也可从 $3-\delta_X(1)=3\int(1+m^2)^{-4}d\rho_X/N_X(1)$ 看出。由磁谱紧性和两端共同界，$3-\delta_X(1)\ge c_0>0$。按换尺度公式，
$$
       N_{\sigma_{\log a} X}(z)
            =\frac{a^{-6}}{a K_X(a)}N_X(z/a^2),\qquad
       (\delta,e,E,w)_{\sigma_{\log a} X}(z)
                         =(\delta,e,E,w)_X(z/a^2).
$$
故 $3-\delta\ge c_0$ 在全部参数成立，$w_X$ 的界为 $1/3\le w_X\le1/c_0$。直接微分给 (3)。这里不用把带前常数的滑动幂估计解释成逐点对数斜率上盖。

有精确等式
$$
   \boxed{\quad
        0<\int E_X(1)\,dm_* =\int e_X(1)\,dm_*
                 =\int w_X(1)\mathcal R_X(1)\,dm_*<\infty .
   \quad}                                                            \tag{4}
$$
前两项由 02 平方积分稿。该稿另证 $\partial\delta_X(1)$ 一次可积，且 $2\partial e=e+\partial\delta-E$，故 $\partial e$ 及 $\mathcal R$ 一次可积。由 (3)，有 $\partial(we)=e-w\mathcal R$。$we$ 和导数都一次可积，按换元对任意固定的有限参数区间积分，再用不变性和 Fubini，得 $\int\partial(we)\,dm_*=0$。这就在无穷总质量的情形证明末式，未把非可积的纯幂项另行取平均。

## 临界差的定量必要条件

仍以 $A_X(t,s)$ 表[临界指数稿 (1)](critical.md)的两截面差。由 (2) 在每枚切线上有
$$
    |\mathcal R_X(z)|
      \le \frac{2z}{N_X(z)}
           \int_0^\infty e^{-zs}\|e^{-h/(4s)}U_z\|
                        \int_0^s t\sqrt{A_X(t,s)}\,dt\,ds .
                                                                    \tag{5}
$$
由 (4)，若 C 失败，则 (5) 右端在 $z=1$ 时乘 $w_X(1)$ 再对 $m_*$ 积分，所得非负数至少为同一严格正的平方积分。这里允许无穷。可测性可由真实截锥模差和单磁波的可测场给出，$c\downarrow0$ 的下极限可取有理数，因开区上的连续性。特别 (5) 不需要在 $m_*$ 上对常数函数作 Cauchy 不等式。

按 02 单磁输入的物理解释，$B_z=\mathcal U_{\Theta}(z)-\mathsf x/2$。因而 (4) 测量的是第一输入为零向、第二输入虚度为 $z$ 时**剔除常数接触项后的一阶导数**。它给压力正平均的另一个必要读数。仅将这个读数写成首系数配对尚未给其非正上界，也未解决 C。
