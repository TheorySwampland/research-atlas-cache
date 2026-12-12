# 真实三孔的交互信息与平方根

**ising-05，条件证明。** 使用[双孔 (3)–(7)](pair.md)及[单孔 (1)](hole.md)的原格输入、本端[三点核 (2)–(5)](../energy/triple.md)。固定一条实际切线。信息量均用自然对数。

## 结论

在真面给出三枚互隔正距的方孔 $B_{s_i}(x_i)$ 以外的全部记录 $o$，孔内记录记 $A_i$。令 $q=\pi(dA_1dA_2dA_3\mid o)$，$\nu_i$ 为其单孔边际，$h=\log(dq/d(\nu_1\nu_2\nu_3))$。保留 $o$ 的真实分布，给定 $o$ 后用
$$
        q_\lambda=\frac{e^{\lambda h}\,\nu_1\nu_2\nu_3}
                         {\int e^{\lambda h}\,d(\nu_1\nu_2\nu_3)} .
$$
$\lambda=1$ 是原表，$\lambda=1/2$ 是原表与边际积的归一几何平均。对这个新律计算
$$
 \mathcal I_\lambda=I_\lambda(A_1:A_2\mid o)
              -I_\lambda(A_1:A_2\mid o,A_3).
$$
两项已对条件变量平均。取单孔稿的单位 $a_{s_i}$。在三点互异的每一紧集上按位置面积和紧支连续测试，
$$
 \boxed{\quad
  a_{s_1}a_{s_2}a_{s_3}\,\mathcal I_\lambda\prod_i d^2x_i
     \ \rightharpoonup\
 E\!\left[(8\lambda^3 k_{12}k_{23}k_{31}
                  -2\lambda^2 c_{123}^2)\prod_i M(dx_i)\right].
 \quad}                                                            \tag{1}
$$
$s_i\downarrow0$ 的相对速率任意，$\lambda$ 可在实紧区间取值。$k_{ij}=k(x_i,x_j)$，$c_{123}=c(x_1,x_2,x_3)$ 是三点稿 (5) 中以 $H=A_1^0$ 为参考的条件截断比值。于是
$$
 \begin{aligned}
   \mathcal I_{1/2}&\quad\text{定标后给 }\tfrac12 N,\\
   \mathcal I_1&\quad\text{定标后给 }2N+4\,E[k_{12}k_{23}k_{31}M^3] .
 \end{aligned}                                                     \tag{2}
$$
末行按测度相加。第三个量 $M^3$ 表三位置的乘积测度。特别地，第一行恢复了[公平报告](../information/report.md)的三点核。若直接用原表，尚有另一项正贡献。

## 三孔同时换入

先在原格固定各孔填法。记 $\Delta_i$ 为第 $i$ 孔从原值换至任选值后的差，$\Delta_J=\prod_{i\in J}\Delta_i$。对每孔取[双孔稿 (3)](pair.md)的上侧壁似然 $K_i$，定义
$$
   \ell_{ij}=\Gamma_\xi(K_i,K_j),\qquad
   b=\kappa_\xi(K_1,K_2,K_3),\qquad \alpha_i=\Delta_i u_H .
$$
有三个只读各自固定邻域内、避开三孔的振幅 $U_i$，$U_i\lesssim s_i^p$，$E\prod_i U_i^2\lesssim\prod_i s_i^3$。这是[双孔稿 (4)](pair.md)用互隔的三份局部替身和逐端相对混合。令 $\delta=\max_i C s_i^p$，常数取到使 $U_i\le\delta$。任意两孔的改动保持第三孔固定，故 $|\ell_{ij}|\lesssim U_iU_j$。把 $K_i-1$ 各自在固定小半盒的外壁上预测，得 $|b|\lesssim U_1 U_2 U_3$，也有 $|\alpha_i|\lesssim U_i$。三内盒分离，故
$$
 \Delta_{123} h
   =2\log\frac{1+\ell_{12}+\ell_{23}+\ell_{31}+b}
                  {(1+\ell_{12})(1+\ell_{23})(1+\ell_{31})}
   =2b+O(\delta U_1U_2U_3).
$$
第一式来自联合壁上的 $E_\xi K_1 K_2 K_3$ 除三份二壁期望，单孔项在混合差中抵消，镜侧相同。第二式每个二次交叉项都包括三种振幅，故无需相近孔径。

按[双孔稿 (5)](pair.md)和三点稿 (5) 前的一致收敛，有
$$
 \begin{aligned}
     \Delta_{ij}h&=2 k_{ij}\alpha_i\alpha_j+o(U_i U_j),\\
     \Delta_{123}h&=2 c_{123}\alpha_1\alpha_2\alpha_3
                                      +o(U_1 U_2 U_3).
 \end{aligned}                                                     \tag{3}
$$
为得三端式，每次把另两枚 $K_j-1,K_l-1$ 分别投射到各自的固定外壁，取积作外读数，上界 $C U_jU_l$。有号秩一给将 $K_i-1$ 换成中心化近面磁窗乘 $\alpha_i/w_i$ 的误差 $C s_i^\eta U_1U_2U_3$，$w_i$ 是该窗对 $H$ 的响应。三次后得到所需比值。每个 $o(\prod U_i)$ 表绝对值受统一趋零量乘所列振幅积控制。原格上以固定小宽度的系数替代，依[双孔稿 (5) 后](pair.md)可取其只依赖 $o$ 的版本，格极限后再去掉此宽度。

## 按真正的新边际中心化

令 $\nu_i^\lambda$ 为 $q_\lambda$ 的实际边际，$\mu_\lambda=\prod_i\nu_i^\lambda$，$L=dq_\lambda/d\mu_\lambda-1$。有
$$
 \|h\|_\infty\le C\delta^2,\qquad
 |\Delta_i h|\le C\delta U_i .
$$
确实固定 $A_i,A_i'$ 后，$\Delta_i h$ 在其余两个坐标上的振荡按两份二重差至多 $C\delta U_i$。原表相对乘积的密度对其余两坐标积分为一，故该差的上下确界夹住零。总振荡界和总积分为一给出第一式。对 $\log(1+L)$ 有同样两界，常数依赖 $\lambda$ 的紧区间。因 $\log(d\nu_i^\lambda/d\nu_i)$ 的坐标振荡至多 $|\lambda|\sup|\Delta_i h|$，且密度积分为一。所有至少二重的差分在 $\log(1+L)$ 中恰为 $\lambda \Delta_J h$。因此
$$
 \begin{aligned}
    \Delta_{ij}L&=\lambda\Delta_{ij}h+O(\delta^2 U_i U_j),\\
    \Delta_{123}L&=\lambda\Delta_{123}h+O(\delta U_1 U_2 U_3).
 \end{aligned}                                                     \tag{4}
$$
可在八个角点上把 $\log(1+L)$ 作分坐标线性插值，再对指数求混合导数并积分。插值后的各混合导数受对应角点差分上盖，项中若拆成两个导数相乘，至少有一个是一阶导数，故有多余的 $\delta$。

记 $P_i^\lambda$ 为对第 $i$ 个坐标按 $\nu_i^\lambda$ 积分。分解
$$
       L=L_{12}+L_{23}+L_{31}+L_{123},\qquad
       L_J=\prod_{i\in J}(1-P_i^\lambda)
                  \prod_{i\notin J}P_i^\lambda L .
$$
常数及单变量项为零。写 $d_i=\int u_H\,\prod_{j\ne i}d\nu_j^\lambda-\int u_H\,d\mu_\lambda$。由双孔稿 (3) 的 $|\Delta_{ij}u_H|\le C U_i U_j$，
$$
       \alpha_i=d_i(A'_i)-d_i(A_i)+O(\delta U_i),\qquad
       D_{s_i}^{x_i}H=d_i(A_i)+O(\delta U_i).
$$
次式用真实单孔补回，条件于其余两孔和 $o$ 后，第 $i$ 孔的真实条件律对 $\nu_i^\lambda$ 的密度比为 $1+O(\delta^2)$，乘单孔振荡 $O(U_i)$ 即可。对 (4) 的各换入量按相应新边际积分，$\Delta_J$ 取换入减原值，故投影时需乘 $(-1)^{|J|}$。代入 (3)，得到
$$
   L_{ij}=2\lambda k_{ij}\,d_i d_j+o(U_i U_j),\qquad
   L_{123}=2\lambda c_{123}\,d_1 d_2 d_3+o(U_1 U_2 U_3).
                                                                    \tag{5}
$$

## 交互信息

对固定 $o$，$\mathcal D(P)=\int(1+P)\log(1+P)\,d\mu_\lambda$，交互信息为 $\sum_{i<j}\mathcal D(L_{ij})-\mathcal D(L)$。展开幂级数，单独一对的项全部去掉。若某坐标只出现一次，由 $P_i^\lambda L_J=0$ 该项积分为零。剩余项每个坐标至少出现两次。二次只有 $-L_{123}^2/2$，三次总次数恰六的项为 $L_{12}L_{23}L_{31}$，系数来自六种次序乘 $1/6$。所有其余项合计至多 $C\delta\prod_i U_i^2$，由 (5) 的上盖和绝对收敛。

代入 (5)，将 $d_i$ 换为 $D_{s_i}^{x_i}H$，将 $\mu_\lambda$ 换回 $q$，后者只付相对 $O(\delta^2)$。按 $o$ 平均得
$$
 \mathcal I_\lambda
   =E_\pi\!\left[(8\lambda^3 k_{12}k_{23}k_{31}
                       -2\lambda^2 c_{123}^2)
                       \prod_i (D_{s_i}^{x_i}H)^2\right]
        +o\!\left(\prod_i s_i^3\right).
$$

最后说明格极限。原表相对三边际积的密度可分解为
$$
  e^h=\frac{\pi(dA_1\mid A_2,A_3,o)}{\pi(dA_1\mid o)}
       \frac{\pi(dA_2\mid A_3,o)}{\pi(dA_2\mid o)} .
$$
两比及每个双孔边际相对两单孔边际积的比，均可按[四核式 (3)–(4)](../../20261211-tangent-uniqueness/fk/projection.md)沿对应孔与其余孔之间割圈，条件组有缺口亦可。故均有强收敛。新律对原律的密度为 $e^{(\lambda-1)h}/E[e^{(\lambda-1)h}\mid o]$。新律的各边际对原边际的密度由此作相应片迹条件期望，有强收敛和一致两边界。所有熵均用这些密度及其对数在原律下积分，因而传递。右侧按[双孔稿末节](pair.md)的固定宽度比值和[单孔标定 (1)](hole.md)三次应用，质量有一致高矩，得 (1)。
