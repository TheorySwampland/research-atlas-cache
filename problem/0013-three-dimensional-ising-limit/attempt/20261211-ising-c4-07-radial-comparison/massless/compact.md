# 真实局域实空间的虚时紧性

沿用 t13v [半壳分解 (3)–(8)][split]、[中间因子 (1)][factor]、[菱形与楔 (1)、(5)][wedge] 的候选输入。全页只取**固定**实际磁切线，未用尺度律。以 $D$ 表物理正能量，$E_t=e^{-tD}$，$\mathcal H=L^2(\pi)$ 为零时面磁迹 Hilbert 空间。$B_R$ 是零时面圆盘，$Q_R$ 是相应开菱形。写
$$
  V(Q_R)=\overline{\mathcal A(Q_R)_{\rm sa}\Omega}^{\ \mathbb R},
  \qquad \mathcal A(Q_R)=\mathcal M(B_R).
$$
则对任意 $R,t>0$，
$$
                   E_t:V(Q_R)\longrightarrow\mathcal H
                 \quad\text{是紧的实线性算子。}                    \tag{1}
$$
只需对给定 $R$ 取某个足够大的 $t$。若 $0<s<t$，谱定理及 Hölder 给 $\|E_s z\|\le\|E_t z\|^{s/t}\|z\|^{1-s/t}$，可从 $t$ 处的 Cauchy 子列传给 $s$。

## 半壳给局域态的正规上盖

固定 $S>R$。平面上按半径分为 $u=B_S$，$m=B_{2S}\setminus B_S$，$v=B_{2S}^{\mathrm{out}}$，仍以同一字母表示各区的全部磁迹。圆周可忽略。给定 $m$，用 $\nu_m,\rho_m$ 表 $u,v$ 的条件边际，以 $p_m$ 表二者的联合密度。按 [半壳分解][split] 的同一乘积表示，把向量乘 $\sqrt{p_m}$，则
$$
   \mathcal H=\int^\oplus L^2(\nu_m)\otimes L^2(\rho_m)\,d\pi(m),
   \qquad
   \mathcal M(B_S)\subset
   \mathcal L=\int^\oplus B(L^2(\nu_m))\otimes 1\,d\pi(m).
$$
这里直接给定整圈 $m$。更新投影的公式中，先用给定 $m$ 的 $\nu_m$ 换参考律，含 $p_m$ 的部分乘平方根后消掉，正如该稿 (3) 后的计算。

取 $t>4S$，令 $G$ 表高度 $t$ 整张平面的记录，$y$ 为上半空间开壳 $5S/4<|\mathbf x|+|z|<3S/2$ 上的体资料，$z$ 是欧氏时间。令 $\mu_m$ 为 $y$ 给定 $m$ 的条件律，$\lambda_{m,v}$ 为 $G$ 给定 $m,v$ 的条件律。记
$$
     k_m(u,v;y,G)=\frac{d\mathcal L(y,G\mid u,m,v)}
                           {d(\mu_m\otimes\lambda_{m,v})}.
$$
$p_m$ 和 $k_m$ 均在 $[c,C]$ 中。确实按 [半壳稿 (4)][split] 的平面条件赔率，分别比较 $u:v\mid m$、$y:G\mid u,m,v$、$y:(u,v)\mid m$、$G:u\mid m,v$。各次都有有界端与另一端正距，其他给定条件都只涉及平面。后面三份密度比相乘给 $k_m$。同样有 $d\mathcal L(G\mid m)/d\mathcal L(G)\le C$。此处允许无限平面，依次用有限片迹穷尽即可。

存在有界正函数 $A_m,C_m$ 满足
$$
       \sqrt{p_m(u,v)}\ k_m(u,v;y,G)
                   = A_m(u;y)\ C_m(v;y,G).                        \tag{2}
$$
用反射的另一份 $(y',G')$。由锐面分隔，给定 $u,m,v$ 两份独立同律。给定 $m,v,y,G,y',G'$ 后，$u$ 对 $\nu_m$ 的条件密度为 (2) 左端及其带撇版本的乘积再归一。由完整开壳分隔，密度只需 $m,y,y'$，因为 $v,G,G'$ 全在壳外，平面 $m$ 的各部分可按壳内、壳上与壳外分别给定。壳内零时面由开壳资料恢复，删去零时面不影响体资料。对数后减去 $\nu_m$ 平均得
$$
   H_m(u;v,y,G)+H_m(u;v,y',G')=J_m(u;y,y'),
$$
$H$ 为 (2) 左端的对数减均值。等式相对于 $\nu_m\rho_m\mu_m^2\lambda_{m,v}^2$ 成立，因各密度双侧有界。对两份 $(y,G)$ 独立积分先得 $H$ 的均值仅依 $m,u$，再只积带撇份，得 $H$ 仅依 $m,u,y$。取 $A=\exp H$ 即证 (2)，两因子均有双向界。

对任意 $b\in L^2(\pi)$，$E_t b=E[b(G)\mid u,m,v]$。因此在上述乘积表示中它是
$$
  \int A_m(\cdot;y) C_m(v;y,G)b(G)\,d\mu_m(y)d\lambda_{m,v}(G).
$$
取 $0\le J\in\mathcal L$，在每个 $m,v$ 处先作用 $J_m^{1/2}$，用 Cauchy–Schwarz 后积分 $v$，并用 $E[|b(G)|^2\mid m]\le C\|b\|^2$，得
$$
 \langle E_t b,J E_t b\rangle
   \le C\|b\|^2\int
       \langle A_m(\cdot;y),J_m A_m(\cdot;y)\rangle\,
                                      d\mu_m(y)d\pi(m)
   = C\|b\|^2\sigma(J).                                            \tag{3}
$$
$\sigma$ 是固定有限正规正泛函。这一步只对局域态作上盖，没有要求给定整面后高平面相对于无条件律有有界密度。

## Schmidt 展开与自伴性

用[中间因子][factor]取 $\mathcal M(B_R)\subset N\subset\mathcal M(B_S)$，$N=B(\mathcal H_1)\otimes1$。这里 $N$ 取在上节的**内侧**，故 (3) 可限制到 $N$。$\Omega$ 对 $N$ 循环且分离，由内菱形循环、外菱形分离得到。于是写
$$
     \Omega=\sum_i\lambda_i e_i\otimes f_i,
      \qquad \lambda_i>0,\quad \lambda_i\downarrow0 ,
$$
两边各是正交基，有限维情形直接完成。令 $P_j$ 为第一因子前 $j$ 维的投影张量恒等。由 (3) 及正规性，
$$
     \|E_t(1-P_j)\|=\|(1-P_j)E_t\|
                   \le C\sigma(1-P_j)^{1/2}\longrightarrow0 .
$$
对 $z=J\Omega$、$J=J^*\in N$、$\|z\|\le1$，其系数为 $J_{il}\lambda_l$，故
$$
   \sum_{i\le j,\ l>n}|J_{il}|^2\lambda_l^2
      \le (\lambda_{n+1}/\lambda_j)^2
           \sum_{i\le j,\ l>n}|J_{li}|^2\lambda_i^2
      \le (\lambda_{n+1}/\lambda_j)^2 .
$$
该估计传到实闭包。先取大 $j$ 再取大 $n$ 即以有限秩截断一致逼近 $E_t$ 在此实单位球的作用。这证明 (1)。没有声称各纤维间同秩逼近，也没有把算子范数有界的核性结论当作向量范数紧性。

[split]: ../../20261211-ising-kac-fold/modular/split.md
[factor]: ../../20261211-ising-kac-fold/modular/factor.md
[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
