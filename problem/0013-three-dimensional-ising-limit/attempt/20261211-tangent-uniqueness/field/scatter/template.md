# 同时校准若干微观根

本页固定[原题][problem]的两条高斯窗方差一实际切线 $X\ne Y$。沿用[小窗分裂][satellite]、[基准窗分离][fragment]与[分离平移解析][resonance]的候选输入。必要时交换两场，固定一列 $r\downarrow0$ 使
$$
    X_r=X(r\,\cdot)/g_X(r)\longrightarrow U,\qquad
    Y_r=Y(r\,\cdot)/g_Y(r)\longrightarrow V,\qquad
    b_r=g_Y(r)/g_X(r)\longrightarrow b<\infty .
$$
$g_Z(r)=\sqrt{K_Z(r)}$。允许 $b=0$。记 $\alpha_{Z,k}(f)$ 为 $M_{Z,f}(t)=E\exp(i t Z(f))$ 的第 $k$ 枚正根。取一枚非负光滑紧支概率模板 $p$，可预先指定。

## 全排名避碰

存在一枚非负光滑紧支概率窗 $f$，使记号 $\alpha_i=\alpha_{X,i}(f),\ \beta_i=\alpha_{Y,i}(f)$ 下
$$
 \boxed{\begin{aligned}
      \alpha_j/\alpha_i&\ne
              \alpha_{U,k}(p)/\alpha_{U,1}(p)
                  &&(i\ne j,\ k\ge1),\\
      \beta_j/\alpha_i&\ne
              \alpha_{V,k}(p)/(b\alpha_{U,1}(p))
                  &&(i,j,k\ge1,\ b>0).
 \end{aligned}}                                                      \tag{1}
$$
事实上可同时避开任意两个预定的可数正数表。

取[根比稿 (1)][resonance]的两枚窗 $f_1,f_2$，其两场第一根之比不同。改用三参数族
$$
             h_\lambda=f_1+\lambda f_2,\qquad
             F=h_\lambda+t\,\tau_{l e_1} h_\lambda,
                     \qquad \lambda,t>0,\quad l>l_0 .
$$
$l_0$ 大到两团之间有第一轴空档。各根联合连续，逐参数实解析，理由同所引稿。若某个固定的 $\alpha_{Y,j}(F)/\alpha_{X,i}(F)$ 在一开盒恒定，按各参数依次延拓，它在全部参数恒定。固定 $\lambda$ 后送 $l\to\infty$，得两份独立的 $h_\lambda$，第二份振幅 $t$。每个排名的极限按两列根合并后计重数。

在任意一场，记 $a_k=\alpha_{Z,k}(h_\lambda)$。对 $0<t<1$，合并根表是 $(a_k)$ 与 $(a_k/t)$。第 $k$ 项从 $a_k$ 首次开始变化的阈值是 $a_1/a_k$，$k=1$ 时阈值取一。确实此前第二份未进入前 $k$，阈值后已有至少 $k$ 项严格小于 $a_k$。两场相应排名的比恒定，两个阈值必须一致，故该常数等于 $\alpha_{Y,1}(h_\lambda)/\alpha_{X,1}(h_\lambda)$，令 $\lambda\to0,\infty$ 矛盾。同一 $X$ 的不同排名阈值严格不同，故相应比也不恒定。按可数闭零集取补再归一即可。

## 一枚模板写入多根

固定整数 $m\ge1$。存在一列共同紧支的非负光滑窗 $p_r$，沿上面的短距列光滑收敛到 $p_*$，满足
$$
 \boxed{\begin{aligned}
     M_{X_r,p_r}(\alpha_i)&=0
                                       &&(1\le i\le m),\\
     M_{V,b p_*}(\beta_j)&\ne0
                                       &&(1\le j\le m).
 \end{aligned}}                                                      \tag{2}
$$
允许 $\alpha_i$ 是 $p_r$ 的任意排名。$p_r$ 可取 $m$ 枚固定平移的 $p$ 的正组合，只有 $m$ 个振幅随 $r$ 作趋于固定正数的微调。$b=0$ 时第二行自动成立。

取 $p(\mathbf c,L)=\sum_{i=1}^m c_i\tau_{iLe_1}p$。令 $L\to\infty$，在 $U,V$ 中相应矩母函数都趋于各自 $m$ 份单窗之积。这可直接按 t16y [多盒展开 (2)][addition]，或由远隔混合及 Wick 正规族得到。振幅、频率在复紧集变化时连同任意固定阶导数成立。令
$$
           c_i^0=\alpha_{U,1}(p)/\alpha_i.
$$
在 $U$ 的独立极限中，映射 $\mathbf c\mapsto(M_{U,p(\mathbf c,L)}(\alpha_i))_{i=1}^m$ 的极限取 $\mathbf c^0$ 为零，Jacobi 矩阵为可逆对角阵。因为由 (1) 只有第 $i$ 因子在 $\alpha_i$ 为零，且其第一根单纯。$V$ 的 $b$ 倍模板在各 $\beta_j$ 处的极限配分非零，也由 (1)。

先取 $L$ 固定充分大。由 $C^1$ 收敛及可逆性，存在近 $\mathbf c^0$ 的正解 $\mathbf c^*$，且 Jacobi 矩阵仍可逆，在 $V$ 一侧也保留非零。再固定各中心，用 $X_r\to U$ 的同一局部 $C^1$ 收敛取得正解 $\mathbf c^r\to\mathbf c^*$。这两步只用简单零的稳定性，例如取极限 Jacobi 的逆 $D$，在小球上用 $c\mapsto c-D F(c)$ 的压缩映射。令 $p_r=p(\mathbf c^r,L)$ 即得 (2)。

## 在两场上的读法

置 $\epsilon=1/g_X(r)$。对任意中心 $x$，微窗
$$
                h_{r,x}(y)=\epsilon r^{-3}p_r((y-x)/r)
$$
在两场中分别是 $X_r(p_r)$ 与 $Y_r(b_r p_r)$ 的读数。$X$ 的单窗远端磁标变为 $\epsilon\mathcal L_{X_r}$；$Y$ 的单窗远端磁标变为 $g_Y(r)^{-1}\mathcal L_{Y_r}$。此处把空间尺度和场单位分开，见[小窗稿 (4)][satellite]及[远端泛函 (3)][charge]。若 $p_r$ 最后再作概率归一，应把它原来的总质量乘回总剂量。下页[双窗组](pair.md)里同一张表中的所有微窗使用完全相同的 $h_{r,0}$ 的平移。

[problem]: ../../../../problem.md
[satellite]: ../sector/satellite.md
[fragment]: ../sector/fragment.md
[resonance]: ../sector/resonance.md
[addition]: ../../../20261211-scale-rigidity/response/addition.md
[charge]: ../../transport/charge.md
