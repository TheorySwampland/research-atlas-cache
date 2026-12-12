# 揭示薄层时的条件互信息变化率

**ising-05，条件证明。** 使用[真面链式法则 (1)–(3)](../energy/chain.md)、[单梯度 (1)](../energy/rank.md)、[三点核 (1)–(5)](../energy/triple.md)与[报告稿](report.md)的前提。此页给出的整层导数在实际切线内计算。位置加权式是二次变差测度的配对，不主张对弯曲面作同一公式。

## 任意两份固定测试

令 $F,G$ 为严格正高度紧支有界读数。$P_s$ 为高度 $s$ 的平面，$\mathcal F_s$ 是截至 $s$ 的下侧资料，$0\le s<s_*$，$s_*$ 严格低于 $F,G$。记
$$
          m_H^s=E[H\mid\mathcal F_s]=u_H^s(\xi_s),\qquad
          \gamma_s=m^s_{FG}-m^s_F m^s_G.
$$
$H=F,G,FG$，最后一个等号来自真面分隔。用 $b_H^s,M^s$ 表在 $P_s$ 的对应相对梯度及其基准测度。记
$$
             c^s=b_{FG}^s-m_F^s b_G^s-m_G^s b_F^s .
$$
有
$$
 \boxed{\quad
        \frac d{ds}E\gamma_s^2
           = 2 E\int [(c^s)^2-2\gamma_s b_F^s b_G^s]\,dM^s.
 \quad}                                                             \tag{1}
$$
事实上把各面同一坐标化后，$u_H^s=e^{-(s_*-s)A}u_H^{s_*}$，故导数为 $A u_H^s$。把 $\gamma_s$ 视作此面上的函数，用[链式 (2)](../energy/chain.md)得
$$
       \partial_s\gamma_s=A\gamma_s-2\int b_F^s b_G^s\,dM^s .
$$
将其配对 $2\gamma_s$，用链式 (1) 即得 (1)。乘积求导可以先在一次空间进行，各单项有一致上确界，且导数在二次空间连续。

## 有限强度的报告

取两份条件独立的二值报告 $Y_1,Y_2$，给定整场后的均值为 $\lambda(F-m_F^0),\mu(G-m_G^0)$，绝对值至多 $1/2$。两份独立发出报告的辅助噪声不并入 $\mathcal F_s$。置
$$
          I(s)=I(Y_1:Y_2\mid\mathcal F_s),\qquad
                u=\lambda\mu\gamma_0 .
$$
省略 $s=0$ 的上标。有
$$
 \boxed{\quad
 I'(0+)=\lambda^2\mu^2 E\int
 \frac{ c^2-2\gamma_0 b_F b_G
                  +\gamma_0^2(\lambda^2 b_F^2+\mu^2 b_G^2)}
      {1-u^2}\,dM .
 \quad}                                                            \tag{2}
$$
特别 $I'(0+)/(\lambda^2\mu^2)$ 在两强度趋零时等于 (1) 的一半取 $s=0$。式 (2) 的有号测度可加权，以下记插入确定性权 $f(z)$ 后的右端为 $I'_f(0+)$。

核对导数。对给定 $\mathcal F_s$ 的报告概率，先除以公平概率 $1/4$。在一对符号 $\epsilon,\eta$ 上，所得相对密度为
$$
 p_s=1+\lambda\epsilon(m_F^s-m_F^0)+\mu\eta(m_G^s-m_G^0)
    +\lambda\mu\epsilon\eta(m_{FG}^s-m_G^0m_F^s-m_F^0m_G^s+m_F^0m_G^0).
$$
在 $s=0$ 时 $p_0=1+\epsilon\eta u$。各增量都是有界鞅增量。$p\log p$ 在这些值域的邻域有界至三阶。为计算 $E(p_s\log p_s)$ 的导数，只需二阶项
$$
     \frac12 E[(p_s-p_0)^2/p_0].
$$
说明余项及协方差的极限。将 $m_H^s-m_H^0$ 换成 $u_H^0(\xi_s)-u_H^0(\xi_0)$，二次范数误差为 $O(s)$，全部变量有界。按链式稿末节，后者四次矩为 $O(s^2)$，二次矩为 $O(s)$。故原增量的三次绝对矩为 $o(s)$。条件于 $\xi_0$，两份替换后增量的乘积经 $s$ 除后在一次空间趋向 $2M_1(H,K)$，由半群对 $u_H^0,u_K^0,u_H^0u_K^0$ 的一次导数及链式 (2) 即得。于是整个导数为
$$
      E\int\frac{(\lambda\epsilon b_F+\mu\eta b_G+
                            \lambda\mu\epsilon\eta c)^2}
                      {1+\epsilon\eta u}\,dM .
$$
对两符号取均匀平均，减掉两份单表相对熵导数 $\lambda^2 E\int b_F^2\,dM$ 和 $\mu^2 E\int b_G^2\,dM$，给 (2)。

## 两份缩小的报告

取 $F=A_i^x,G=A_j^y$ 的有界壳替身、$f$ 为光滑紧支面权，在三组水平位置都互隔固定正距时，
$$
       \boxed{\quad
  \frac{d(i)d(j)}{\lambda^2\mu^2}\,I'_f(0+)
       \ \rightharpoonup\ -\int f(z)N(x,y,z)\,d^2z
                            \qquad(i,j\downarrow0).
       \quad}                                                       \tag{3}
$$
左侧在固定正强度下成立，收敛按 $x,y$ 的紧支光滑测试解释，对所有允许的正强度一致。这里 $i,j$ 是长度。测试与各壳有正间隔，故可按分离条件矩换回原磁窗。

先将 (2) 中分母换成一并去掉 $\gamma_0^2$ 项。由[报告稿 (2)](report.md)有 $|\gamma_0|\le C i^p j^p$，$p>1$。对固定 $i,j$，用[能量测度 (1)](../energy/measure.md)将 $c^2\,M$ 与 $\gamma_0 b_F b_G M$ 各自换成第三端点 $A_h^z$ 的有限宽形式，再送 $h\downarrow0$。第三端的条件三点展开可见[报告稿 (3)](report.md)。由[三点稿 (3)–(4)](../energy/triple.md)，两项乘 $d(i)d(j)$ 后各自有固定上盖，故分母费用趋零。对额外一项，用[两端标定 (1)、(4)](../../20261211-ising-c4-03-even-channel/plane/energy.md)给 $E\int |f| b_F^2\,dM\le C i^3$，得
$$
        d(i)d(j)E\int |f|\gamma_0^2 b_F^2\,dM
                         \le C i^{2p} j^{2p-3}.
$$
为使不同宽度任意趋零，进一步在 $F,G$ 两端保留独立的局部振幅。设这些振幅为 $U_i,V_j$，各自只读分离小片底面，$|\gamma_0|\lesssim U_iV_j$，$U_i\lesssim i^p$，$EU_i^2\lesssim i^3$，$V_j$ 同理。对第三处 $z$，用 $W_h$ 表该处局部振幅，$|\Gamma_\xi(A_h^z,F)|\lesssim W_h U_i$。于是以有限 $h$ 展开该项后上盖为
$$
      C d(i)d(j)d(h) E[U_i^4 V_j^2 W_h^2] \le C i^{2p}.
$$
先在原格按相对混合做，三个有限尺度的条件矩可传到场，再令 $h\downarrow0$。另一项同理。这时余下量正好是[三点稿 (3)](../energy/triple.md)取负号再积 $f$，联合极限即给 (3)。

故同一有号核一方面是[三表交互信息](report.md)的首项，另一方面为整层条件互信息变化在分离区域的二次变差密度。其负号也对应 $V_z$ 的非对角部分。没有对全部三组位置包含任意近邻的联合积分取极限，亦未证明该变化率处处定号。
