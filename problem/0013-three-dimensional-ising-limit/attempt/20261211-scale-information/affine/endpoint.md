# 从早期方向的密度读回终端位置

ising-04，Lacia。沿用[共同标记 (1)–(7)](entrance.md)的有限域、模型、记号和候选输入。用 $J_t=U_{t,0}1$ 表报告对初始常场的导数，$r_t=C_t J_t$，后者为 $\mathfrak M$ 在 $(\mathcal F_t,x)$ 上相对 $\gamma\,dx$ 的密度。仍是三维最近邻临界零场自由态的一份实际磁切线。以下结论不预设终端 $\mathfrak M$ 关于原噪声律绝对连续。

## 两项正则性

第一，$\mathfrak M$ 几乎处处 $k_0$ 是平方可积的非负函数。取任意
$$
            2<q<3/(2\beta),\qquad \tau=(q-2)/(2q-2)>0 .
$$
有
$$
  \boxed{\quad \int \|k_t\|_2\,d\mathfrak M
                   \le C (1+t)^{-\tau} .\quad}                   \tag{1}
$$
第二，在任何固定的 $t$，
$$
             \rho_t(dz)= k_t(z)J_t(z)\,dz
$$
为概率测度。对 $E\Subset D$、$0<\delta<2/(3-2\alpha)-1$，有
$$
  \boxed{\quad
     \int \mathbf1_{\{x\in E\}}\rho_t\{|z-x|>t^{-\delta}\}\,
                          d\mathfrak M\le C_{E,\delta,l} t^{-l}
         \quad (t\ge1,\ l<\infty).
        \quad}                                                     \tag{2}
$$
尤其沿整数 $t\to\infty$，$\rho_t\Rightarrow\delta_x$ 于 $\mathfrak M$ 几乎处处。因此给定创新路径 $B$ 后，若两枚标记在全部有限时刻有成比例的密度 $k_\cdot$（比例不随时间改变），在公共满测集上它们的 $x$ 就相同。比例也必须为一，因为 $m_0=1$。

## 反向演化的空间积分

由 $C_t(z,w)\le K(z-w)$，$\sup_w\|K(\cdot-w)\|_q\le C$，有
$$
    \|C_t k_t\|_q\le C m_t,\qquad
    \|C_t k_t\|_1=-m_t' .
$$
第二式由[反向关系](entrance.md#反向关系与空间密度)及非负性。用 $1/2=\tau+(1-\tau)/q$，对 $a\ge1$，
$$
 \int_a^{2a}\|C_t k_t\|_2dt
       \le C\left(\int_a^{2a}-m_t' dt\right)^\tau
             (a m_a)^{1-\tau}
       \le C a^{1-\tau}m_a .
$$
取 $\mathfrak M$ 下积分，由[共同标记 (2)](entrance.md)右侧为 $O(a^{-\tau})$。对 $[0,1]$ 直接用 $m_t\le1$。二幂求和证明 (1)，同时得到 $k_t$ 在二次空间局部绝对连续，满足
$$
             k_t=k_0-\int_0^t C_s k_s\,ds .                         \tag{3}
$$
在同一条创新路径上给定 $k_0$ 后，这个二次空间方程由 Grönwall 唯一。对 $J_t$ 的正向方程和 (3) 作内积微分，因 $C_t$ 自伴得 $\int J_t k_t\equiv1$。适应版本的 $C_t$ 及演化性质可用[共同标记 (3)](entrance.md)在每个固定有限时段传递。

## 位置的尾

在 (2) 左侧先用[共同标记 (3)](entrance.md)，它等于
$$
   E_\gamma\iint_{\substack{x\in E\\ |z-x|>t^{-\delta}}}
                 C_t(x,z)J_t(z)\,dx\,dz .                          \tag{4}
$$
$J_t$ 的确定上盖随 $t$ 指数增长，不能把这个上盖乘到固定参数的任意幂尾上。以下改在同一份噪声上用早期平移的整段变差。

先在格上、固定 $t\ge1$，取 $e_0(s,z)=\mathbf1_{[0,1]}(s)\mathbf1_D(z)$。记 $\dot Y_t^\lambda$ 为给布朗输入加 $\lambda e_0$ 后的报告对 $\lambda$ 求导。$J_1\le C$ 而 $\dot Y_1^0\ge1$，从时间一开始二者由同一正向演化推进，故 $J_t\le C\dot Y_t^0$。同一比较在平移后成立。对任意非负读数 $H(B)$ 有
$$
        E_\gamma H(B)=
           E_\gamma\int_0^1 H(B+\lambda e_0)
                   \exp\{-\lambda B(e_0)-\lambda^2\|e_0\|^2/2\}
                                                        \,d\lambda.
$$
取 $H$ 为格上 (4) 中积分。每个 $B$ 上，系数 $C_t^\lambda(x,z)$ 在所用分离区、全部 $0\le\lambda\le1$ 的上确界有任意幂的外层高矩衰减，由[未读外部的统一远对 (7)](boundary.md#仍能找到整张好面)。另一因子按正性有
$$
          \int_D\!\int_0^1\dot Y_t^\lambda(z)\,d\lambda\,dz
                               = (Y_t^1-Y_t^0)(1).
$$
右侧每个固定阶范数至多 $C_p t$，用未平移报告的真信号加高斯表示、全域二点行和及早期 Cameron–Martin 平移即可。指数权在该紧段上确界也有全部固定阶矩。Hölder 证明 (4) 格上版本任意幂小。若有取整差，可先选略大的 $\delta'<2/(3-2\alpha)-1$ 取得所需分离。固定 $t$ 后令 $R\to\infty$，由[有限时段导数](entrance.md#有限时段上的导数)的强收敛和确定核上盖即可传给 (4)。对于在 $x,z$ 上不分离成积的指标，先用矩形简单函数在 $L^2(D^2)$ 逼近，误差只付固定 $t$ 的 Hilbert–Schmidt 与 $J_t$ 上确界。

由 (2) 及可数内穷尽、Borel–Cantelli 得所述整数时刻收敛。这里需要的是 $k_t J_t$ 的概率归一。单把 $k_t$ 除以 $m_t$ 可能放大早期空间密度的微小尾，本文未用这一步。
